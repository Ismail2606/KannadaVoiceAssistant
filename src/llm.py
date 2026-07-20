from ollama import chat
from config import LLM_MODEL, SYSTEM_PROMPT


def ask_llm(prompt):

    if not prompt.strip():
        return ""

    try:
        response = chat(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            options={
                "temperature": 0.2,
                "top_p": 0.9,
                "repeat_penalty": 1.15,
                "num_predict": 100,
                "num_ctx": 2048,
            },
        )

        return response["message"]["content"].strip()

    except Exception as e:
        print("LLM Error:", e)
        return ""


if __name__ == "__main__":
    while True:
        user = input("You: ")

        if user.lower() == "exit":
            break

        print(ask_llm(user))