import os
import sys

import soundfile as sf
import torch
from huggingface_hub import hf_hub_download

from config import (
    OUTPUT_AUDIO,
    REFERENCE_AUDIO,
    REFERENCE_TEXT,
)

# ---------------------------------------------------------------------
# Add IndicF5 to Python path
# ---------------------------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDICF5_ROOT = os.path.join(PROJECT_ROOT, "IndicF5")

if INDICF5_ROOT not in sys.path:
    sys.path.insert(0, INDICF5_ROOT)

# ---------------------------------------------------------------------
# IndicF5 Imports
# ---------------------------------------------------------------------
from f5_tts.infer.utils_infer import (
    load_model,
    load_vocoder,
    preprocess_ref_audio_text,
    infer_process,
)

from f5_tts.model import DiT

# ---------------------------------------------------------------------
# Device
# ---------------------------------------------------------------------
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

print("Loading IndicF5...")

# ---------------------------------------------------------------------
# Download vocab and checkpoint
# ---------------------------------------------------------------------
VOCAB_FILE = hf_hub_download(
    repo_id="ai4bharat/IndicF5",
    filename="checkpoints/vocab.txt",
)

CHECKPOINT = hf_hub_download(
    repo_id="ai4bharat/IndicF5",
    filename="model.safetensors",
)

# ---------------------------------------------------------------------
# Load Vocoder
# ---------------------------------------------------------------------
VOCODER = load_vocoder(
    vocoder_name="vocos",
    is_local=False,
    device=DEVICE,
)

# ---------------------------------------------------------------------
# Load IndicF5 Model
# ---------------------------------------------------------------------
MODEL = load_model(
    DiT,
    dict(
        dim=1024,
        depth=22,
        heads=16,
        ff_mult=2,
        text_dim=512,
        conv_layers=4,
    ),
    ckpt_path=CHECKPOINT,
    vocab_file=VOCAB_FILE,
    mel_spec_type="vocos",
    device=DEVICE,
)

print("IndicF5 Ready")

# ---------------------------------------------------------------------
# Text to Speech
# ---------------------------------------------------------------------
def text_to_speech(text: str):

    ref_audio, ref_text = preprocess_ref_audio_text(
        str(REFERENCE_AUDIO),
        REFERENCE_TEXT,
    )

    wav, sample_rate, _ = infer_process(
        ref_audio,
        ref_text,
        text,
        MODEL,
        VOCODER,
        device=DEVICE,
    )

    sf.write(
        str(OUTPUT_AUDIO),
        wav,
        sample_rate,
    )