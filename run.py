import asyncio
from tts import synthesize_speech

async def main():
    try:
        filename, params = await synthesize_speech("Hello there", "very excited", "static")
        with open("test_result.txt", "w") as f:
            f.write(f"Success! {filename}")
    except Exception as e:
        with open("test_result.txt", "w") as f:
            f.write(f"Error: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main())
