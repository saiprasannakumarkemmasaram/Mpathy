import asyncio
from engine import EmotionEngine
from tts import synthesize_speech
import sys

async def main():
    engine = EmotionEngine()
    tests = [
        "This is good.",
        "This is the best news ever I am so happy!!",
        "I am absolutely furious and angry right now!",
        "Are you really sure this is a good idea?",
        "I'm devastated, everything is ruined.",
        "Whoa I didn't expect that at all!"
    ]
    
    for text in tests:
        print(f"Testing: {text}")
        sys.stdout.flush()
        data = engine.analyze_emotion(text)
        emotion = data['top_emotion']
        filename, params = await synthesize_speech(text, emotion)
        print(f"Emotion: {emotion}")
        print(f"Params: {params}")
        sys.stdout.flush()

if __name__ == "__main__":
    asyncio.run(main())
