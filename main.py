import os
import asyncio
import traceback
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import logging

from engine import EmotionEngine
from tts import synthesize_speech

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bootstrapping the app
app = FastAPI(title="Mpathy", description="Dynamic Emotion-Driven Synthesized Speech")

# Mount 'static' directory to serve audio and UI
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Expose the HTML directly on the root
@app.get("/")
def serve_frontend():
    index_path = os.path.join("static", "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "index.html missing! Create it in the 'static' folder."}

# Start the NLP engine
engine = EmotionEngine()

@app.get("/api/debug")
def get_debug_info():
    import edge_tts, inspect
    try:
        import sys
        return {
            "edge_tts_dir": dir(edge_tts),
            "communicate_dir": dir(edge_tts.Communicate),
            "python_path": sys.executable,
        }
    except Exception as e:
        return {"error": str(e)}


class SynthesisRequest(BaseModel):
    text: str

@app.post("/api/synthesize")
async def process_synthesis(req: SynthesisRequest):
    """
    Accepts a string, runs it through the Zero-Shot Emotion model, 
    maps it to acoustic parameters, and builds an .mp3.
    """
    text = req.text.strip()
    if not text:
         raise HTTPException(status_code=400, detail="Input text is required!")
    
    logger.info(f"Processing Text: '{text}'")
    
    try:
        # Phase 1: Emotion Pipeline — timeout after 20s
        emotion_data = await asyncio.wait_for(
            asyncio.to_thread(engine.analyze_emotion, text),
            timeout=20.0
        )
        detected_emotion = emotion_data['top_emotion']
        logger.info(f"Detected emotion: {detected_emotion} ({emotion_data['confidence']:.2%})")

        # Phase 2: Speech Generation — timeout after 30s
        audio_filename, tts_params = await asyncio.wait_for(
            synthesize_speech(text=text, emotion_label=detected_emotion, output_dir="static"),
            timeout=30.0
        )

        return {
            "status": "success",
            "text": text,
            "nlp_analysis": emotion_data,
            "tts_parameters": tts_params,
            "audio_url": f"/static/{audio_filename}"
        }

    except asyncio.TimeoutError:
        msg = "Request timed out — NLP or TTS took too long (check your internet connection)."
        logger.error(msg)
        raise HTTPException(status_code=504, detail=msg)
    except Exception as e:
        logger.error(f"Failed to generate Mpathy clip: {e}\n{traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, log_level="info")
