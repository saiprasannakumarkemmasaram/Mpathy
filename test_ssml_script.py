import asyncio
import edge_tts

async def main():
    text = '<emphasis level="strong">Wow!</emphasis> That is amazing.'
    comm = edge_tts.Communicate(text, "en-US-AriaNeural")
    await comm.save('test_ssml.mp3')

if __name__ == "__main__":
    asyncio.run(main())
