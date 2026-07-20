import librosa
import torch
from transformers import AutoModel

from config import AUDIO_FILE, LANGUAGE

print("Loading Indic ASR model...")

model = AutoModel.from_pretrained(
    "ai4bharat/indic-conformer-600m-multilingual",
    trust_remote_code=True
)

def speech_to_text():
    audio, sr = librosa.load(
        AUDIO_FILE,
        sr=16000,
        mono=True
    )

    audio = torch.tensor(audio).unsqueeze(0)

    text = model(audio, LANGUAGE, "ctc")

    if isinstance(text, list):
        text = text[0]

    text = text.strip()

    if not text:
        return ""

    return text


if __name__ == "__main__":
    print("Text:", speech_to_text())