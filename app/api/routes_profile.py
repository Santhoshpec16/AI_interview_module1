from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.resume.resume_parser import parse_resume
from app.services.transcript.stt_service import transcribe_audio
from app.services.consolidation.profile_merger import merge_profile

router = APIRouter()


@router.post("/build_candidate_profile")
async def build_candidate_profile(
    resume: UploadFile = File(...),
    audio: UploadFile = File(...)
):

    # resume parser uses UploadFile directly
    resume_data = await parse_resume(resume)

    # save audio temporarily
    audio_path = f"temp_{audio.filename}"
    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    transcript_data = await transcribe_audio(audio_path)

    profile = merge_profile(resume_data, transcript_data)

    os.remove(audio_path)

    return profile