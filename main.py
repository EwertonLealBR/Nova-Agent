import asyncio
import re
import random
from dotenv import load_dotenv

from app.voice.wake_word import WakeWordListener
from app.voice.input import VoiceInput
from app.agent.agent import MailAgent
from app.voice.output import VoiceOutput
from app.ui.nova_ui import NovaUI


load_dotenv()


WELCOME_MESSAGES = [
    "audio/nova_welcome_1.mp3",
    "audio/nova_welcome_2.mp3",
    "audio/nova_welcome_3.mp3",
]


# =============================================================
# TEXT CLEANING
# =============================================================

def clean_ai_text(text: str) -> str:

    if not text:
        return ""

    text = str(text)

    # Remove markdown formatting.
    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("`", "")

    # Remove markdown headings.
    text = re.sub(
        r"^\s*#+\s*",
        "",
        text,
        flags=re.MULTILINE,
    )

    # Remove bullet formatting.
    text = re.sub(
        r"^\s*[-*•]\s+",
        "",
        text,
        flags=re.MULTILINE,
    )

    # Remove excessive whitespace.
    text = " ".join(
        text.split()
    )

    return text.strip()


# =============================================================
# STANDBY
# =============================================================

def is_standby_command(text: str) -> bool:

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
        re.search(
            pattern,
            text,
        )
        for pattern in standby_patterns
    )


# =============================================================
# SUBTITLE CHUNKING
# =============================================================

def make_subtitle_chunks(
    text: str,
    max_words: int = 7,
    max_chars: int = 48,
):
    """
    Split Nova's response into short subtitle chunks.

    Each chunk is deliberately small so it fits inside
    the Dynamic Island without wrapping.
    """

    words = text.split()

    chunks = []
    current = []

    for word in words:

        candidate = (
            " ".join(
                current + [word]
            )
        )

        if (
            len(current) >= max_words
            or len(candidate) > max_chars
        ):

            if current:
                chunks.append(
                    " ".join(current)
                )

            current = [word]

        else:

            current.append(word)

    if current:
        chunks.append(
            " ".join(current)
        )

    return chunks


# =============================================================
# SUBTITLE + TTS
# =============================================================

async def handle_command(
    agent,
    voice,
    voice_output,
    ui,
):

    print()
    print(
        "🎙️ Nova is listening for your command..."
    )

    ui.set_listening(
        "Listening..."
    )

    filename = voice.record(
        filename="input.wav",
        max_duration=30,
        silence_duration=1.2,
    )

    text = await voice.transcribe(
        filename
    )

    text = text.strip()

    if text:

        ui.set_user_text(
            text
        )

    print()
    print("=" * 60)
    print("YOU SAID")
    print("=" * 60)
    print(text)

    if not text:

        print(
            "No command detected."
        )

        ui.set_listening(
            "Listening..."
        )

        return True

    # ---------------------------------------------------------
    # STANDBY
    # ---------------------------------------------------------

    if is_standby_command(text):

        print()
        print(
            "🛑 Standby command detected."
        )

        ui.set_standby()

        return False

    # ---------------------------------------------------------
    # TOOL ACKNOWLEDGEMENT
    # ---------------------------------------------------------

    acknowledgement_played = False

    async def handle_tool_call(
        tool_call
    ):

        nonlocal acknowledgement_played

        if acknowledgement_played:
            return

        acknowledgement_played = True

        tool_name = tool_call.name

        print()
        print(
            f"🔊 Acknowledgement for: "
            f"{tool_name}"
        )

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

    # ---------------------------------------------------------
    # WORKING
    # ---------------------------------------------------------

    ui.set_working()

    print()
    print(
        "🧠 Nova is thinking..."
    )

    response = await agent.start(
        text,
        on_tool_call=handle_tool_call,
    )

    response = clean_ai_text(
        response
    )

    print()
    print("=" * 60)
    print("NOVA")
    print("=" * 60)
    print(response)

    # ---------------------------------------------------------
    # SPEAK + SUBTITLES
    # ---------------------------------------------------------

    print()
    print(
        "🔊 Nova is speaking..."
    )
    voice_output.speak(response)

    ui.set_completed()

    # ---------------------------------------------------------
    # BACK TO LISTENING
    # ---------------------------------------------------------

    ui.set_listening(
        "Listening..."
    )

    return True


# =============================================================
# MAIN
# =============================================================

async def main():

    # ---------------------------------------------------------
    # CORE COMPONENTS
    # ---------------------------------------------------------

    agent = MailAgent()

    voice = VoiceInput()

    voice_output = VoiceOutput()

    # ---------------------------------------------------------
    # UI
    # ---------------------------------------------------------

    ui = NovaUI()
# Give GTK time to initialize.
    await asyncio.sleep(
        0.5
    )

    ui.set_standby()

    # ---------------------------------------------------------
    # STARTUP
    # ---------------------------------------------------------

    print()
    print("=" * 60)
    print("🚀 NOVA STARTING")
    print("=" * 60)

    welcome_audio = random.choice(
        WELCOME_MESSAGES
    )

    print(
        f"🔊 Nova startup message: "
        f"{welcome_audio}"
    )

    await asyncio.to_thread(
        voice_output.play_file,
        welcome_audio,
    )

    print(
        "✅ Nova is online."
    )

    # ---------------------------------------------------------
    # WAKE WORD
    # ---------------------------------------------------------

    listener = WakeWordListener(
        wake_word="nova",
    )

    # ---------------------------------------------------------
    # MAIN LOOP
    # ---------------------------------------------------------

    while True:

        # -----------------------------------------------------
        # STANDBY
        # -----------------------------------------------------

        ui.set_standby()

        await listener.wait_for_wake(
            voice
        )

        # -----------------------------------------------------
        # ACTIVATED
        # -----------------------------------------------------

        ui.set_listening(
            "Listening..."
        )

        print()
        print(
            "⚡ Nova activated."
        )

        print(
            "💬 Conversation mode started."
        )

        print(
            'Say "standby" whenever you want '
            'Nova to stop listening.'
        )

        # -----------------------------------------------------
        # CONVERSATION
        # -----------------------------------------------------

        while True:

            continue_conversation = (
                await handle_command(
                    agent,
                    voice,
                    voice_output,
                    ui,
                )
            )

            if not continue_conversation:
                break

            print()
            print(
                "🎙️ Continuing conversation..."
            )

        # -----------------------------------------------------
        # RETURN TO STANDBY
        # -----------------------------------------------------

        ui.set_standby()

        print()
        print("=" * 60)
        print(
            "NOVA IS GOING TO STANDBY"
        )
        print("=" * 60)
        print()

        await asyncio.sleep(
            4
        )


# =============================================================
# ENTRY POINT
# =============================================================

if __name__ == "__main__":

    asyncio.run(
        main()
    )