from jiwer import wer
from models.asr import transcribe_audio

def normalize(text):
    return text.lower().strip().replace("?", "").replace(".", "")

reference = "where is my order"
prediction = transcribe_audio("test.wav")

reference = normalize(reference)
prediction = normalize(prediction)

print("Reference:", reference)
print("Prediction:", prediction)

error = wer(reference, prediction)
print("WER:", error)