import os
import asyncio
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


async def transcribe_audio(file_path: str):

    def run_transcription():
        with open(file_path, "rb") as audio_file:
            return client.audio.transcriptions.create(
                file=audio_file,
                model="whisper-large-v3",
                response_format="verbose_json",
                language="en",
                prompt="This audio contains a person speaking in an interview or self-introduction setting. The speech is conversational English where the speaker may describe their background, education, experiences, interests, or answer questions."
            )

    transcription = await asyncio.to_thread(run_transcription)

    return transcription