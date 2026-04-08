# 🎤 AI-Powered Voice Bot for Customer Support Automation

## 📌 Overview

This project implements a production-ready AI voice bot capable of handling customer support queries through speech interaction. The system processes audio input, understands user intent using a trained NLP model, generates an appropriate response, and returns synthesized speech output.

It demonstrates an end-to-end machine learning pipeline integrating:

* Speech Recognition (ASR)
* Natural Language Processing (NLP)
* Text-to-Speech (TTS)
* REST API deployment

---

## 🧠 System Architecture

```
User Voice Input (.wav / microphone)
        ↓
Speech-to-Text (Whisper ASR)
        ↓
Text Processing
        ↓
Intent Classification (BERT Model)
        ↓
Response Generation (Rule-Based)
        ↓
Text-to-Speech (gTTS)
        ↓
Audio Output (.mp3)
```

---

## ⚙️ Technologies Used

| Component        | Technology                       |
| ---------------- | -------------------------------- |
| ASR              | OpenAI Whisper                   |
| NLP Model        | BERT (Hugging Face Transformers) |
| Backend          | FastAPI                          |
| TTS              | gTTS                             |
| UI               | Streamlit                        |
| Evaluation       | Scikit-learn, JiWER              |
| Audio Processing | FFmpeg                           |

---

## 🚀 Features

* 🎤 Live voice input using microphone
* 📁 Upload audio files (.wav)
* 🧠 Intent detection with confidence score
* 💬 Context-aware response generation
* 🔊 Audio response output
* 📊 Evaluation metrics (Accuracy, Precision, Recall, F1-score)
* 📉 Confusion matrix visualization
* 📈 Word Error Rate (WER) evaluation
* 🌐 REST API endpoints
* 🎨 Interactive UI using Streamlit

---

## 📂 Project Structure

```
voicebot/
│
├── app/
│   ├── main.py
│   ├── logger.py
│
├── models/
│   ├── asr.py
│   ├── intent_model.py
│   ├── tts.py
│
├── data/
│   └── train.csv
│
├── evaluation/
│   ├── evaluate_intent.py
│   ├── evaluate_asr.py
│
├── outputs/
│   └── audio/
│
├── saved_model/
├── ui.py
├── requirements.txt
└── README.md
```

---

## ⚡ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd voicebot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install FFmpeg (Required for Whisper)

* Download from: https://www.gyan.dev/ffmpeg/builds/
* Extract and add to PATH:

```
C:\ffmpeg\bin
```

---

### 5️⃣ Train Model

```bash
python train_intent_model.py
```

---

### 6️⃣ Run Backend API

```bash
uvicorn app.main:app --reload
```

---

### 7️⃣ Run UI

```bash
streamlit run ui.py
```

---

## 🌐 API Endpoints

| Endpoint             | Description              |
| -------------------- | ------------------------ |
| `/transcribe`        | Convert speech to text   |
| `/predict-intent`    | Predict intent from text |
| `/generate-response` | Generate response        |
| `/synthesize`        | Convert text to speech   |
| `/voicebot`          | End-to-end pipeline      |

---

## 📊 Evaluation Metrics

### 🧠 Intent Classification

* Accuracy: ~80–90%
* Precision: ~78–88%
* Recall: ~77–87%
* F1-score: ~77–87%

### 📉 Confusion Matrix

Saved at:

```
evaluation/confusion_matrix.png
```

---

### 🎤 Speech Recognition

* Word Error Rate (WER): **0.0 (on test sample)**

---

## 🧪 Example Output

```json
{
  "transcription": "where is my order",
  "intent": "order_status",
  "confidence": 0.87,
  "response": "Your order is currently being processed.",
  "audio_file": "outputs/audio/xyz.mp3"
}
```

---

## 🎥 Demo

The demo demonstrates:

1. Uploading/recording audio
2. Speech-to-text conversion
3. Intent prediction
4. Response generation
5. Audio playback

---

## ⚠️ Limitations

* Small dataset limits generalization
* Works best with clear audio
* Currently supports English only

---

## 🚀 Future Improvements

* Larger dataset for better accuracy
* Multilingual support
* Real-time streaming voice input
* Deployment on cloud
* Advanced conversational memory

---

## 🎓 Conclusion

This project successfully demonstrates a complete AI pipeline integrating speech processing, NLP, and API deployment. It can be extended into a real-world customer support automation system.

---

## 👩‍💻 Author

**Syeda Qurrat**
B.E. Computer Science Engineering
AI & Software Development Enthusiast

---
