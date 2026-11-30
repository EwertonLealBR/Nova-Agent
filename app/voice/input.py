import os
import wave

import numpy as np
import sounddevice as sd
from groq import AsyncGroq
from dotenv import load_dotenv

load_dotenv()


class VoiceInput:

    def __init__(self):
        self.client = AsyncGroq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.sample_rate = 16000
        self.channels = 1

    def record(
        self,
        filename: str = "input.wav",
        max_duration: int = 30,
        silence_duration: float = 1.2,
        silence_threshold: int = 500,
        start_timeout: float = 8.0,
    ):
        print()
        print("🎤 Listening...")

        block_duration = 0.1
        block_size = int(
            self.sample_rate * block_duration
        )

        chunks = []

        started = False
        silence_time = 0.0
        elapsed = 0.0

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="int16",
            blocksize=block_size,
        ) as stream:

            while elapsed < max_duration:

                audio, overflowed = stream.read(
                    block_size
                )

                if overflowed:
                    print("⚠️ Audio input overflow detected.")

                audio = audio.copy()

                chunks.append(audio)

                samples = (
                    audio
                    .astype(np.float32)
                    .flatten()
                )

                rms = np.sqrt(
                    np.mean(samples ** 2)
                )

                elapsed += block_duration

                if rms >= silence_threshold:

                    if not started:
                        started = True
                        print(
                            "🎙️ Speech detected..."
                        )

                    silence_time = 0.0

                elif started:

                    silence_time += block_duration

                    if (
                        silence_time
                        >= silence_duration
                    ):
                        break

                elif elapsed >= start_timeout:

                    print(
                        "⏱️ No speech detected."
                    )

                    break

        print("🎤 Recording finished.")

        if not chunks:
            return filename

        audio_data = np.concatenate(
            chunks,
            axis=0,
        )

        with wave.open(
            filename,
            "wb",
        ) as wav_file:

            wav_file.setnchannels(
                self.channels
            )

            wav_file.setsampwidth(2)

            wav_file.setframerate(
                self.sample_rate
            )

            wav_file.writeframes(
                audio_data.tobytes()
            )

        return filename

    async def transcribe(
        self,
        filename: str,
    ) -> str:

        with open(
            filename,
            "rb",
        ) as audio_file:

            transcription = (
                await self.client.audio.transcriptions.create(
                    file=audio_file,
                    model="whisper-large-v3-turbo",
                    response_format="json",
                    language="en",
                    temperature=0.0,
                )
            )

        return transcription.text.strip()