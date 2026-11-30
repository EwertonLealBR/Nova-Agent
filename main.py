import asyncio
import re

from dotenv import load_dotenv

from app.voice.wake_word import WakeWordListener
from app.voice.input import VoiceInput
from app.agent.agent import MailAgent
from app.voice.output import VoiceOutput
import random

load_dotenv()

WELCOME_MESSAGES = [
    "audio/nova_welcome_1.mp3",
    "audio/nova_welcome_2.mp3",
    "audio/nova_welcome_3.mp3",
]
def is_standby_command(text: str) -> bool:
    """
    Detect commands that should return Nova to wake-word standby mode.
    """

    text = text.lower().strip()

    standby_patterns = [
    r"\bstandby\b",
    r"\bstand by\b",
    r"\bgo to standby\b",
    r"\bgo to stand by\b",
    r"\bgo standby\b",
    r"\bgo stand by\b",
    r"\benter standby\b",
    r"\benter stand by\b",
    r"\breturn to standby\b",
    r"\breturn to stand by\b",
    r"\bstop listening\b",
    r"\bstop listening to me\b",
]

    return any(
        re.search(pattern, text)
        for pattern in standby_patterns
    )


async def handle_command(
    agent,
    voice,
    voice_output,
):
    """
    Listen for and process one command.

    Returns:
        True  -> continue active conversation
        False -> return to standby mode
    """

    print()
    print("🎙️ Nova is listening for your command...")

    filename = voice.record(
        filename="input.wav",
        max_duration=30,
        silence_duration=1.2,
    )

    text = await voice.transcribe(filename)

    print()
    print("=" * 60)
    print("YOU SAID")
    print("=" * 60)
    print(text)

    if not text:
        print("No command detected.")
        return True

    # --------------------------------------------------
    # STANDBY CHECK
    # --------------------------------------------------

    if is_standby_command(text):
        print()
        print("🛑 Standby command detected.")
        return False

    # --------------------------------------------------
    # ACKNOWLEDGEMENT
    # --------------------------------------------------

    acknowledgement_played = False

    async def handle_tool_call(tool_call):
        nonlocal acknowledgement_played

        # Only acknowledge once per user command.
        if acknowledgement_played:
            return

        acknowledgement_played = True

        tool_name = tool_call.name

        print()
        print(f"🔊 Acknowledgement for: {tool_name}")

        if tool_name == "read_unread_emails":
            await asyncio.to_thread(
                voice_output.play_mail_acknowledgement
            )

        elif tool_name == "develop_project":
            await asyncio.to_thread(
                voice_output.play_project_acknowledgement
            )

        else:
            await asyncio.to_thread(
                voice_output.play_acknowledgement
            )

    # --------------------------------------------------
    # AGENT
    # --------------------------------------------------

    print()
    print("🧠 Nova is thinking...")

    response = await agent.start(
        text,
        on_tool_call=handle_tool_call,
    )

    print()
    print("=" * 60)
    print("NOVA")
    print("=" * 60)
    print(response)

    print()
    print("🔊 Nova is speaking...")

    voice_output.speak(response)

    return True

async def main():

    agent = MailAgent()
    voice = VoiceInput()
    voice_output = VoiceOutput()
        # --------------------------------------------------
    # NOVA STARTUP
    # --------------------------------------------------

    print()
    print("=" * 60)
    print("🚀 NOVA STARTING")
    print("=" * 60)

    welcome_audio = random.choice(WELCOME_MESSAGES)

    print(f"🔊 Nova startup message: {welcome_audio}")

    await asyncio.to_thread(
        voice_output.play_file,
        welcome_audio,
    )

    print("✅ Nova is online.")

    listener = WakeWordListener(
        wake_word="hey_jarvis",
        threshold=0.1,
    )

    while True:

        # --------------------------------------------------
        # STANDBY MODE
        # --------------------------------------------------

        listener.wait_for_wake()

        print()
        print("⚡ Nova activated.")
        print("💬 Conversation mode started.")
        print('Say "standby" whenever you want Nova to stop listening.')

        # --------------------------------------------------
        # ACTIVE CONVERSATION MODE
        # --------------------------------------------------

        while True:

            continue_conversation = await handle_command(
                agent,
                voice,
                voice_output,
            )

            if not continue_conversation:
                break

            print()
            print("🎙️ Continuing conversation...")


        # --------------------------------------------------
        # RETURN TO STANDBY
        # --------------------------------------------------
        print()
        print("=" * 60)
        print("NOVA IS GOING TO STANDBY")
        print("=" * 60)
        print()

        # Give the microphone/audio pipeline time to settle
        await asyncio.sleep(1.5)

if __name__ == "__main__":
    asyncio.run(main())