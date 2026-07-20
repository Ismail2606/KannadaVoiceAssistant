# Kannada Voice Assistant

An offline AI-powered Kannada Voice Assistant built using Speech-to-Text (STT), Large Language Model (LLM), and Text-to-Speech (TTS) technologies.

## Features

- Offline speech recognition
- Kannada conversational AI
- Natural Kannada speech synthesis
- Modular architecture
- Easy to extend and customize

---

## Technology Stack

| Component | Model |
|-----------|-------|
| STT | AI4Bharat Indic Conformer 600M |
| LLM | Gemma 3 4B (Ollama) |
| TTS | AI4Bharat IndicF5 |

---

## Project Structure

```
KannadaVoiceAssistant/
│
├── audio/
├── IndicF5/
├── src/
│   ├── audio_utils.py
│   ├── config.py
│   ├── llm.py
│   ├── main.py
│   ├── stt.py
│   └── tts.py
│
├── requirements.txt
├── current_packages.txt
└── README.md
```

---

## Pipeline

```
Microphone
      │
      ▼
Speech Recording
      │
      ▼
AI4Bharat Indic Conformer 600M
      │
      ▼
Recognized Kannada Text
      │
      ▼
Gemma 3 4B (Ollama)
      │
      ▼
Generated Response
      │
      ▼
IndicF5
      │
      ▼
Kannada Speech Output
```

---

## Installation

Clone the repository:

```bash
git clone git@github.com:Ismail2606/KannadaVoiceAssistant.git
```

Create a virtual environment:

```bash
python3 -m venv kannada_env
```

Activate it:

```bash
source kannada_env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python3 src/main.py
```

---

## Development Summary

During development, multiple approaches were evaluated.

### Speech-to-Text

- Qualcomm Whisper
- Faster Whisper (Base)
- Faster Whisper (Small)
- AI4Bharat Indic Conformer 600M (Final)

### Large Language Models

- Qwen 1.5B
- Qwen 3B
- Qwen 7B
- Gemma 3 4B (Final)

### Text-to-Speech

- Piper
- Parler TTS
- Coqui XTTS
- Indic Voices TTS
- AI4Bharat IndicF5 (Final)

---

## Current Status

- Speech recording working
- STT working
- LLM working
- TTS working
- End-to-end offline pipeline working
