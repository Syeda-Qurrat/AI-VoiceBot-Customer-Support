from gtts import gTTS
import os
import uuid

OUTPUT_DIR = "outputs/audio"

def text_to_speech(text):
    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join(OUTPUT_DIR, filename)

    tts = gTTS(text=text, lang="en")
    tts.save(filepath)

    return filepath