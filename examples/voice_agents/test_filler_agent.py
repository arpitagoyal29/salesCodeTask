"""Test agent specifically for testing the filler filter functionality.

This agent is configured to make it easy to test the filler filter:
- Simple instructions
- Logs filler filter events clearly
- Easy to interrupt and test
"""

import logging
import os
from dotenv import load_dotenv

from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    UserInputTranscribedEvent,
    cli,
    room_io,
)
from livekit.plugins import groq, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

logger = logging.getLogger("filler-test-agent")
logging.basicConfig(level=logging.INFO)

load_dotenv()


class FillerTestAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=(
                "Your name is TestBot. You are a helpful assistant for testing filler word filtering. "
                "Keep your responses SHORT (1-2 sentences max). "
                "When the user says something, respond briefly and then continue talking "
                "so they can test interrupting you with filler words like 'umm' or 'hmm'. "
                "Do not use emojis, asterisks, or markdown in your responses."
            )
        )

    async def on_enter(self):
        # Start with a greeting that gives the user time to test
        self.session.generate_reply(
            instructions="Greet the user and tell them you're ready for testing. "
            "Then start talking about something interesting to give them time to test interruptions."
        )


server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: JobContext):
    await ctx.connect()

    # Log when user input is transcribed (to see filler filter in action)
    def on_user_input_transcribed(ev: UserInputTranscribedEvent):
        logger.info(f"📝 User said: '{ev.transcript}' (final: {ev.is_final})")

    # Use Groq LLM (FREE tier available, very fast!)
    # Alternative: Use Google Gemini (also free tier)
    #   llm=google.LLM(model="gemini-2.0-flash-001")
    #   Requires: GOOGLE_API_KEY environment variable
    
    session = AgentSession(
        # Use Deepgram for STT (good confidence scores)
        stt="deepgram/nova-3",
        # Use Groq LLM (FREE - get API key from https://console.groq.com/)
        # Fast and free alternative to OpenAI
        llm=groq.LLM(model="llama-3.3-70b-versatile"),
        # Use Cartesia for TTS (good quality)
        tts="cartesia/sonic-2:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        # Turn detection
        turn_detection=MultilingualModel(),
        vad=silero.VAD.load(),
        # Enable preemptive generation
        preemptive_generation=True,
        # Enable false interruption resume (so we can test fillers)
        resume_false_interruption=True,
        false_interruption_timeout=1.0,
    )

    # Listen for transcription events
    session.on("user_input_transcribed", on_user_input_transcribed)

    await session.start(
        agent=FillerTestAgent(),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(),
        ),
    )


if __name__ == "__main__":
    cli.run_app(server)

