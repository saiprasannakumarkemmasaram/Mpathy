# Mpathy — The Empathy Engine

> **Mpathy** is an emotion-aware, AI-powered speech synthesis engine. It listens to what you write, detects the underlying emotional tone using a zero-shot NLP model, and speaks it back with dynamically modulated voice — adjusting speed, volume, and pitch to match the emotion in real time.

---

## 🎯 What It Does

You type a sentence. Mpathy:
1. Runs your text through a **zero-shot NLP classifier** to detect granular emotional states (e.g. *"slightly sad"*, *"very excited"*, *"furious"*)
2. Maps that emotion to a precise set of **vocal prosody parameters** — rate, volume and pitch
3. Synthesizes high-quality speech using **Microsoft Edge TTS** with those parameters applied
4. Streams the resulting `.mp3` back to a sleek web UI where you can play it instantly

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend API | [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) |
| NLP Engine | [HuggingFace Transformers](https://huggingface.co/) — `typeform/distilbert-base-uncased-mnli` (Zero-Shot Classification) |
| TTS Engine | [edge-tts](https://github.com/rany2/edge-tts) — Microsoft Edge Neural TTS |
| Frontend | Vanilla HTML/CSS/JS with glassmorphism design |
| Deep Learning | [PyTorch](https://pytorch.org/) (CPU inference) |

---

## 📁 Project Structure

```
empathy-engine/
├── main.py            # FastAPI server — routes, startup, orchestration
├── engine.py          # NLP emotion detection (zero-shot classifier)
├── tts.py             # Text-to-speech synthesis with prosody mapping
├── requirements.txt   # Python dependencies
├── static/
│   └── index.html     # Frontend UI (served by FastAPI)
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites

- Python **3.10+** installed and on your PATH
- An active internet connection (required for TTS synthesis via Edge TTS)
- Git (for cloning)

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/mpathy.git
cd mpathy
```

### Step 2 — Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

**Activate it:**

- **Windows:** `venv\Scripts\activate`
- **macOS/Linux:** `source venv/bin/activate`

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ PyTorch is included for CPU inference. The first install may take a few minutes. The NLP model weights (~250MB) are downloaded automatically on first run from HuggingFace and cached locally.

### Step 4 — Run the Server

```bash
python -m uvicorn main:app --port 8000
```

Wait for this message in the terminal:
```
INFO:     Application startup complete.
```

### Step 5 — Open the App

Navigate to **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

Type any sentence, click **Synthesize Speech**, and listen to Mpathy read it back with the detected emotion applied.

---

## 🧠 Design Choices

### NLP: Zero-Shot Classification

Instead of training a custom emotion model, Mpathy uses **zero-shot classification** with `typeform/distilbert-base-uncased-mnli` — a lightweight distillation of BERT fine-tuned on the Multi-Genre Natural Language Inference (MNLI) corpus.

**Why zero-shot?**
- No labelled emotion dataset needed
- The candidate label *names themselves* encode the semantic meaning (e.g. `"very sad"`, `"furious"`)
- Easily extensible — adding a new emotion is a single string addition, no retraining required
- Fast enough for real-time inference on CPU

### Granular Emotion Labels

Most sentiment systems output binary (positive/negative) or coarse 6-class (happy, sad, angry, fear, disgust, surprise) labels. Mpathy uses **19 granular, intensity-graded labels** across 7 emotional families:

| Family | Labels (low → high intensity) |
|---|---|
| Excitement | `slightly excited` → `excited` → `very excited` |
| Sadness | `slightly sad` → `sad` → `very sad` |
| Anger | `annoyed` → `angry` → `furious` |
| Concern | `concerned` → `very concerned` |
| Surprise | `surprised` → `shocked` |
| Curiosity | `curious` → `highly inquisitive` |
| Special | `patient and calming`, `guilty and apologetic`, `neutral` |

This granularity lets the voice modulation feel *proportional* — a "slightly sad" sentence sounds subtly subdued, while a "very sad" sentence sounds markedly slow and soft.

### Emotion → Voice Parameter Mapping

The core logic in `tts.py` maps each emotional state to three **prosody parameters** supported by Edge TTS:

| Parameter | Effect |
|---|---|
| `rate` | Speed of speech (`+25%` = much faster, `-25%` = much slower) |
| `volume` | Loudness (`+30%` = louder, `-30%` = quieter) |
| `pitch` | Tone frequency in Hz (`+20Hz` = higher/brighter, `-20Hz` = lower/darker) |

**Mapping rationale:**

- **Excitement/Surprise** → Fast rate + High volume + High pitch. Neurologically, excited speech is faster and higher-pitched — this mirrors natural human vocal patterns.
- **Sadness** → Slow rate + Low volume + Low pitch. Grief slows articulation and drops energy out of the voice.
- **Anger** → Fast rate + High volume + *Low pitch*. Anger raises energy but the pitch drops as the voice becomes more guttural/tense (distinct from excitement which raises pitch).
- **Concern** → Slow rate + Slightly soft + Low pitch. A worried voice is measured, careful, and subdued.
- **Curiosity** → Slightly slow rate + Raised pitch. Inquisitive speech tends to lilt upward at the end of phrases.
- **Calming** → Slow + Soft + Slightly low. Deliberately measured and gentle.
- **Apologetic** → Very slow + Very soft + Slightly low. A guilty/sorry voice is restrained and lacks confidence.

This design means every emotion family has a **unique signature combination** — no two emotions produce the same parameter set.

---

## 🔌 API Reference

### `POST /api/synthesize`

**Request body:**
```json
{ "text": "I can't believe we actually won!" }
```

**Response:**
```json
{
  "status": "success",
  "text": "I can't believe we actually won!",
  "nlp_analysis": {
    "top_emotion": "very excited",
    "confidence": 0.847,
    "all_scores": { "very excited": 0.847, "excited": 0.09, ... }
  },
  "tts_parameters": {
    "voice": "en-US-AriaNeural",
    "rate": "+25%",
    "volume": "+20%",
    "pitch": "+20Hz",
    "emotion": "very excited"
  },
  "audio_url": "/static/mpathy_abc123.mp3"
}
```

---

## 📜 License

MIT License — free to use, modify and distribute.
