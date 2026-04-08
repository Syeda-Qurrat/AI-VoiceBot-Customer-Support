from fastapi import FastAPI, UploadFile, File
import shutil
import os

from models.asr import transcribe_audio
from models.intent_model import predict_intent
from models.response import generate_response
from models.tts import text_to_speech

app = FastAPI()

TEMP_AUDIO = "temp.wav"


# ----------- TRANSCRIBE ----------- #
@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    try:
        with open(TEMP_AUDIO, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = transcribe_audio(TEMP_AUDIO)

        return {"text": text}

    except Exception as e:
        return {"error": str(e)}


# ----------- INTENT ----------- #
@app.post("/predict-intent")
def intent(text: str):
    try:
        intent, confidence = predict_intent(text)
        return {"intent": intent, "confidence": confidence}

    except Exception as e:
        return {"error": str(e)}


# ----------- RESPONSE ----------- #
@app.post("/generate-response")
def response(intent: str):
    try:
        reply = generate_response(intent)
        return {"response": reply}

    except Exception as e:
        return {"error": str(e)}


# ----------- TTS ----------- #
@app.post("/synthesize")
def synthesize(text: str):
    try:
        audio_file = text_to_speech(text)
        return {"audio": audio_file}

    except Exception as e:
        return {"error": str(e)}


# ----------- FULL PIPELINE ----------- #
@app.post("/voicebot")
async def voicebot(file: UploadFile = File(...)):
    try:
        with open(TEMP_AUDIO, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Step 1: ASR
        text = transcribe_audio(TEMP_AUDIO)

        # Step 2: Intent
        intent, confidence = predict_intent(text)

        # Step 3: Response
        response = generate_response(intent)

        # Step 4: TTS
        audio = text_to_speech(response)

        return {
            "transcription": text,
            "intent": intent,
            "confidence": confidence,
            "response": response,
            "audio_file": audio
        }

    except Exception as e:
        return {"error": str(e)}