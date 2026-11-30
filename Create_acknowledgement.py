import os
from pathlib import Path

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

OUTPUT_DIR = Path("audio")
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "nova_welcome_3.mp3"

ACKNOWLEDGEMENT = "Yo boss! Welcome back, Systems are online"

VOICE_ID = "pFZP5JQG7iQjIQuC4Bku"
MODEL = "eleven_v4_turbo"


def generate_audio(api_key: str):
    client = ElevenLabs(api_key=api_key)

    audio = client.text_to_speech.convert(
        text=ACKNOWLEDGEMENT,
        voice_id=VOICE_ID,
        model_id=MODEL,
        output_format="mp3_44100_128",
    )

    with open(OUTPUT_FILE, "wb") as f:
        for chunk in audio:
            f.write(chunk)


def main():
    primary_key = os.getenv("ELEVENLABS_API_KEY")
    fallback_key = os.getenv("ELEVENLABS_FALLBACK_API")

    try:
        if not primary_key:
            raise RuntimeError("Primary ElevenLabs key not found.")

        print("Using primary ElevenLabs key...")
        generate_audio(primary_key)

    except Exception as primary_error:
        print(f"Primary ElevenLabs failed: {primary_error}")

        if not fallback_key:
            raise RuntimeError(
                "Primary failed and ELEVENLABS_FALLBACK_API is not configured."
            )

        print("Using fallback ElevenLabs key...")
        generate_audio(fallback_key)

    print()
    print(f"✓ Acknowledgement created: {OUTPUT_FILE}")
    print(f"✓ Text: {ACKNOWLEDGEMENT}")


if __name__ == "__main__":
    main()