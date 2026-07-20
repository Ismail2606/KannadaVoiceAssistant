from audio_utils import record_audio, play_audio
from stt import speech_to_text
from llm import ask_llm
from tts import text_to_speech


def main():
    print("\n========== Kannada Voice Assistant ==========\n")

    try:
        # Record user audio
        print("🎤 Listening...")
        record_audio()

        # Speech to Text
        print("📝 Transcribing...")
        text = speech_to_text()

        if not text:
            print("❌ No speech detected.")
            return

        print(f"\n👤 User: {text}")

        # LLM Response
        print("\n🤖 Generating response...")
        reply = ask_llm(text)

        if not reply:
            print("❌ Failed to generate response.")
            return

        print(f"\n🤖 Assistant: {reply}")

        # Text to Speech
        print("\n🔊 Speaking...")
        text_to_speech(reply)

        # Play generated audio
        play_audio()

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    while True:
        main()

        choice = input("\nPress Enter to continue or type 'q' to quit: ")

        if choice.lower() == "q":
            print("\nGoodbye!")
            break