import asyncio

from app.voice.input import VoiceInput


async def main():

    voice = VoiceInput()

    filename = voice.record(
        filename="input.wav",
        max_duration=10,
        silence_duration=1.2,
    )

    text = await voice.transcribe(filename)

    print()
    print("=" * 60)
    print("TRANSCRIPTION")
    print("=" * 60)
    print(text)
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())