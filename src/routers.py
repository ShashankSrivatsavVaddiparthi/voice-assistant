# Imports
import os
from fastapi import APIRouter, UploadFile, File
from src.stt import timestamp, transcribe_audio, save_transcript
from datetime import datetime
transcribe_router = APIRouter(tags=["Transcribe"])

@transcribe_router.post("/transcribe")
async def transcribe_endpoint(audio_file: UploadFile = File(...)):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    audio_dir = os.path.join("data", "input", "audio")
    os.makedirs(audio_dir, exist_ok=True)
    audio_path = os.path.join(audio_dir, f"{ts}.wav")

    with open(audio_path, "wb") as f:
        f.write(await audio_file.read())
    
    text = transcribe_audio(audio_path)
    save_transcript(text, ts)

    return {"timestamp": ts, "text": text}