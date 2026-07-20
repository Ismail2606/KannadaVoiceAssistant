import subprocess
from pathlib import Path

from pydub import AudioSegment
from pydub.silence import detect_nonsilent

from config import (
    AUDIO_FILE,
    OUTPUT_AUDIO,
    MIC_DEVICE,
    SAMPLE_RATE,
    CHANNELS,
    RECORD_DURATION,
)


def record_audio():
    """
    Record audio from microphone and save as input.wav
    """

    # print("🎤 Recording...")

    subprocess.run(
        [
            "arecord",
            "-D", MIC_DEVICE,
            "-f", "S16_LE",
            "-r", str(SAMPLE_RATE),
            "-c", str(CHANNELS),
            "-d", str(RECORD_DURATION),
            str(AUDIO_FILE),
        ],
        check=True,
    )

    trim_audio(AUDIO_FILE, AUDIO_FILE)

    print("✅ Recording completed.")


def trim_audio(input_file, output_file):
    """
    Remove leading and trailing silence.
    """

    audio = AudioSegment.from_wav(str(input_file))

    nonsilent = detect_nonsilent(
        audio,
        min_silence_len=300,
        silence_thresh=audio.dBFS - 16,
    )

    if not nonsilent:
        audio.export(str(output_file), format="wav")
        return output_file

    start = max(0, nonsilent[0][0] - 150)
    end = min(len(audio), nonsilent[-1][1] + 150)

    trimmed = audio[start:end]

    trimmed.export(str(output_file), format="wav")

    return output_file


def play_audio():
    """
    Play generated output.wav
    """

    print("🔊 Playing response...")

    subprocess.run(
        [
            "aplay",
            str(OUTPUT_AUDIO),
        ],
        check=True,
    )


if __name__ == "__main__":

    record_audio()  #record audio from microphone and save as input.wav

    play_audio()    #play generated output.wav