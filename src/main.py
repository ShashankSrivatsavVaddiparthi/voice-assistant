from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Voice Assistant (MVP)")

@app.get("/")
def root():
    return {"status": "ok"}