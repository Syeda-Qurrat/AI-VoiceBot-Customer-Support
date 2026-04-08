import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_NAME = "bert-base-uncased"
NUM_LABELS = 10

AUDIO_OUTPUT_DIR = os.path.join(BASE_DIR, "../outputs/audio")
os.makedirs(AUDIO_OUTPUT_DIR, exist_ok=True)