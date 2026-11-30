import re


class WakeWordListener:

    def __init__(self, wake_word="nova"):
        self.wake_word = wake_word.lower()

    @staticmethod
    def contains_wake_word(text: str, wake_word: str = "nova") -> bool:
        return bool(
            re.search(
                rf"\b{re.escape(wake_word)}\b",
                text.lower(),
            )
        )

    async def wait_for_wake(self, voice):

        print()
        print("=" * 60)
        print("NOVA IS LISTENING")
        print("=" * 60)
        print('Say: "Nova"')
        print("Press Ctrl+C to stop.")
        print("=" * 60)

        while True:

            filename = voice.record(
                filename="wake_input.wav",
                max_duration=5,
                silence_duration=0.8,
                start_timeout=3.0,
            )

            text = await voice.transcribe(filename)

            if not text:
                continue

            print(f"👂 {text}")

            if self.contains_wake_word(
                text,
                self.wake_word,
            ):
                print()
                print("⚡ NOVA WAKE WORD DETECTED!")
                print(f"Detected: {text}")
                return