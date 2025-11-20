from fastapi import FastAPI
from dotenv import load_dotenv
from src.routers import transcribe_router

load_dotenv()

app = FastAPI(title="Voice Assistant (MVP)")

@app.get("/")
def root():
    return {"status": "ok"}

app.include_router(transcribe_router)