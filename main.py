import asyncio
import edge_tts

async def main():

    print("Reading English translation...")

    with open("english_translation.txt", "r", encoding="utf-8") as file:
        text = file.read().strip()

    if not text:
        print("ERROR: English translation is empty.")
        return

    print("Characters:", len(text))
    print("Generating English voice...")

    communicate = edge_tts.Communicate(
        text,
        "en-US-GuyNeural"
    )

    await communicate.save("english_audio_new.mp3")

    print("Voice generation completed successfully.")
    print("Saved: english_audio_new.mp3")


asyncio.run(main())