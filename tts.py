import edge_tts
import uuid
import os
import logging
import asyncio

logger = logging.getLogger(__name__)

# Using Aria, a high quality English voice that supports SSML easily
DEFAULT_VOICE = "en-US-AriaNeural" 

async def synthesize_speech(text: str, emotion_label: str, output_dir: str = "static") -> tuple[str, dict]:
    """
    Synthesizes speech and dynamically modulates Voice Rate, Volume, and Pitch
    based on the NLP detected emotion context.
    Returns a tuple of (generated_filename, requested_parameters_dict).
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = f"mpathy_{uuid.uuid4().hex[:8]}.mp3"
    filepath = os.path.join(output_dir, filename)
    
    # Base parameters for "Neutral"
    rate, volume, pitch = "+0%", "+0%", "+0Hz"
    
    # Granular Emotion & Intensity Mapping
    # Every emotion is explicitly mapped to unique prosody values
    if emotion_label == "very excited":
        rate, volume, pitch = "+25%", "+20%", "+20Hz"
    elif emotion_label == "excited":
        rate, volume, pitch = "+15%", "+10%", "+15Hz"
    elif emotion_label == "slightly excited":
        rate, volume, pitch = "+5%", "+5%", "+5Hz"

    elif emotion_label == "very sad":
        rate, volume, pitch = "-25%", "-25%", "-25Hz"
    elif emotion_label == "sad":
        rate, volume, pitch = "-15%", "-15%", "-15Hz"
    elif emotion_label == "slightly sad":
        rate, volume, pitch = "-5%", "-5%", "-5Hz"

    elif emotion_label == "furious":
        rate, volume, pitch = "+20%", "+30%", "-20Hz"
    elif emotion_label == "angry":
        rate, volume, pitch = "+10%", "+20%", "-10Hz"
    elif emotion_label == "annoyed":
        rate, volume, pitch = "-5%", "+5%", "-5Hz"

    elif emotion_label == "very concerned":
        rate, volume, pitch = "-15%", "-10%", "-15Hz"
    elif emotion_label == "concerned":
        rate, volume, pitch = "-10%", "-5%", "-10Hz"

    elif emotion_label == "shocked":
        rate, volume, pitch = "+20%", "+20%", "+25Hz"
    elif emotion_label == "surprised":
        rate, volume, pitch = "+15%", "+10%", "+15Hz"

    elif emotion_label == "highly inquisitive":
        rate, volume, pitch = "-10%", "+5%", "+15Hz"
    elif emotion_label == "curious":
        rate, volume, pitch = "-5%", "+0%", "+10Hz"

    elif emotion_label == "patient and calming":
        rate, volume, pitch = "-15%", "-15%", "-10Hz"
    elif emotion_label == "guilty and apologetic":
        rate, volume, pitch = "-25%", "-30%", "-15Hz"

    logger.info(f"Synthesizing [{emotion_label}] -> Rate: {rate}, Volume: {volume}, Pitch: {pitch}")
    
    parameters = {
        "voice": DEFAULT_VOICE,
        "rate": rate,
        "volume": volume,
        "pitch": pitch,
        "emotion": emotion_label,
    }

    # Use edge-tts native prosody parameters — no raw SSML injection
    communicate = edge_tts.Communicate(
        text=text,
        voice=DEFAULT_VOICE,
        rate=rate,
        volume=volume,
        pitch=pitch
    )
    
    # Save the physical payload to disk
    await communicate.save(filepath)
    
    return filename, parameters
