import asyncio
import edge_tts


async def test():

    text = "Minyamir is in front of you."

    communicate = edge_tts.Communicate(
        text,
        "en-US-AriaNeural"
    )

    await communicate.save(
        "test_voice.mp3"
    )

    print("Voice generated successfully!")


asyncio.run(test())