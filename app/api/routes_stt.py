from fastapi import APIRouter, UploadFile, File
import tempfile
import os

from app.services.transcript.stt_service import transcribe_audio

router = APIRouter()


@router.post("/transcribe_audio")
async def transcribe_audio_endpoint(file: UploadFile = File(...)):

    suffix = file.filename.split(".")[-1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{suffix}") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    result = await transcribe_audio(tmp_path)

    os.remove(tmp_path)

    return {
        "transcript": result.text,
        "segments": result.segments
    }