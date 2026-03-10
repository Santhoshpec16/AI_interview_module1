from fastapi import FastAPI
from app.api.routes_resume import router as resume_router
from app.api.routes_stt import router as stt_router

from app.api.routes_profile import router as profile_router



app = FastAPI(title="Module 1 - Candidate Intelligence")

app.include_router(resume_router)
app.include_router(stt_router)
app.include_router(profile_router)

@app.get("/")
def root():
    return {"message": "Module 1 is running"}
