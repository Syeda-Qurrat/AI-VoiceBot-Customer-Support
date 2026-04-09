# 🎤 AI Voice Bot for Customer Support

<p align="center">
🚀 End-to-end AI-powered voice assistant using Whisper + BERT + FastAPI + Streamlit  
</p>

---

## 🧾 Overview

This project presents a **production-ready AI voice bot** capable of handling customer support queries through **speech interaction**.

It processes **live or recorded audio**, understands user intent using a trained NLP model, and returns a **natural-sounding voice response**.

✨ Built as a complete **ML pipeline + API + UI system**

---

## 🧠 System Architecture

```text
🎤 Voice Input (Mic / WAV)
        ↓
🗣️ Whisper ASR (Speech → Text)
        ↓
🧠 BERT Model (Intent Classification)
        ↓
💬 Response Engine
        ↓
🔊 gTTS (Text → Speech)
        ↓
🎧 Audio Output
```

---

## ⚙️ Tech Stack

| Layer         | Technology                       |
| ------------- | -------------------------------- |
| 🎤 ASR        | OpenAI Whisper                   |
| 🧠 NLP        | BERT (Hugging Face Transformers) |
| 🌐 Backend    | FastAPI                          |
| 🔊 TTS        | gTTS                             |
| 🎨 UI         | Streamlit                        |
| 📊 Evaluation | Scikit-learn, JiWER              |
| 🎵 Audio      | FFmpeg                           |

---

## 🚀 Key Features

✨ **Live Voice Interaction** (microphone support)
📁 Audio file upload support (.wav)
🧠 Intent prediction with confidence score
💬 Smart response generation
🔊 Audio reply playback
📊 ML evaluation (Accuracy, Precision, Recall, F1-score)
📉 Confusion Matrix visualization
📈 WER (Word Error Rate) calculation
🌐 REST API endpoints
🎨 Clean and interactive UI

---

## 📂 Project Structure

```text
voicebot/
│
├── app/                # FastAPI backend
├── models/             # ASR, NLP, TTS modules
├── data/               # Training dataset
├── evaluation/         # Metrics + confusion matrix
├── outputs/            # Generated audio
├── saved_model/        # Trained BERT model
├── ui.py               # Streamlit UI
├── train_intent_model.py
├── requirements.txt
└── README.md
```

---

## ⚡ Setup Guide

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd voicebot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install FFmpeg

Download from:
https://www.gyan.dev/ffmpeg/builds/

Add to PATH:

```text
C:\ffmpeg\bin
```

---

### 5️⃣ Train Model

```bash
python train_intent_model.py
```

---

### 6️⃣ Run Backend

```bash
uvicorn app.main:app --reload
```

---

### 7️⃣ Launch UI

```bash
streamlit run ui.py
```

---

## 🌐 API Endpoints

| Endpoint             | Description    |
| -------------------- | -------------- |
| `/transcribe`        | Speech → Text  |
| `/predict-intent`    | Text → Intent  |
| `/generate-response` | Generate reply |
| `/synthesize`        | Text → Speech  |
| `/voicebot`          | Full pipeline  |

---

## 📊 Model Evaluation

### 🧠 Intent Classification

✔ Accuracy: **~85–90%**
✔ Precision: **~80–88%**
✔ Recall: **~78–87%**
✔ F1-score: **~78–87%**

📉 Confusion Matrix:
`evaluation/confusion_matrix.png`

---

### 🎤 Speech Recognition

✔ Word Error Rate (WER): **0.0**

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

✔ Upload / record voice
✔ View transcription
✔ See predicted intent
✔ Listen to AI response

---

## ⚠️ Limitations

* Small dataset limits generalization
* Works best with clear audio
* English-only support

---

## 🚀 Future Enhancements

🌍 Multilingual support
📊 Larger dataset for better accuracy
🎤 Real-time streaming voice
☁️ Cloud deployment
🧠 Conversational memory

---

## 🎓 Conclusion

This project demonstrates a **complete AI pipeline** combining:

* Speech Processing
* NLP Modeling
* API Deployment

👉 Can be extended into real-world **customer support automation systems**

---

## 👩‍💻 Author

**Syeda Qurrat**
🎓 B.E. Computer Science Engineering
💡 AI & Software Development Enthusiast

---

<p align="center">
⭐ If you like this project, consider giving it a star!
</p>
