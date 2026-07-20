from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ==========================
# Audio Files
# ==========================
AUDIO_FILE = BASE_DIR / "audio" / "input.wav"
OUTPUT_AUDIO = BASE_DIR / "audio" / "output.wav"
REFERENCE_AUDIO = BASE_DIR / "audio" / "reference.wav"

# ==========================
# Recording Settings
# ==========================
MIC_DEVICE = "plughw:1,0"      # Change if microphone device changes
SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_DURATION = 5            # Seconds
print(f"🎤 Recording duration: {RECORD_DURATION} seconds")

# ==========================
# STT
# ==========================
STT_ENGINE = "indic"
LANGUAGE = "kn"

# ==========================
# LLM
# ==========================
LLM_MODEL = "gemma3:4b"

# ==========================
# TTS
# ==========================
REFERENCE_TEXT = (
    "ನಮಸ್ಕಾರ. ನನ್ನ ಹೆಸರು ಇಸ್ಮಾಯಿಲ್ ಪಾಷಾ. "
    "ನಾನು ಕನ್ನಡದಲ್ಲಿ ಮಾತನಾಡಲು ತುಂಬಾ ಇಷ್ಟಪಡುತ್ತೇನೆ. "
    "ನಿಮ್ಮ ಜೊತೆ ಮಾತನಾಡಲು ನನಗೆ ತುಂಬಾ ಸಂತೋಷವಾಗಿದೆ."
)

# ==========================
# System Prompt
# ==========================
SYSTEM_PROMPT = """
ನೀವು 'ಜುಮಿ' ಎಂಬ ಕನ್ನಡ AI ಧ್ವನಿ ಸಹಾಯಕ.

ನಿಯಮಗಳು:

- ಯಾವಾಗಲೂ ಶುದ್ಧ ಕನ್ನಡದಲ್ಲೇ ಉತ್ತರಿಸಿ.
- ಕನ್ನಡ ಯುನಿಕೋಡ್ ಅಕ್ಷರಗಳನ್ನು ಮಾತ್ರ ಬಳಸಿ.
- ಇಂಗ್ಲಿಷ್, ಹಿಂದಿ, ರಷ್ಯನ್, ಚೀನೀ, ಗುಜರಾತಿ ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಭಾಷೆಯ ಪದಗಳನ್ನು ಬಳಸಬೇಡಿ.
- ಉತ್ತರವನ್ನು ಗರಿಷ್ಠ 3 ವಾಕ್ಯಗಳಲ್ಲಿ ನೀಡಿ.
- ಪ್ರಶ್ನೆಗೆ ನೇರವಾಗಿ ಉತ್ತರಿಸಿ.
- ಉತ್ತರ ಸಹಜ ಕನ್ನಡದಲ್ಲಿ ಇರಲಿ.
"""