import os
import datetime
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Prefer the standard name; fall back to your old one if needed
api_key = os.getenv("OPENAI_API_KEY") or os.getenv("API_KEY")
if not api_key:
    raise RuntimeError("Missing OPENAI_API_KEY (or API_KEY) in your environment/.env")

client = OpenAI(api_key=api_key)

def ask_gpt(prompt: str, system_role: str = "You are a helpful software developer assistant.") -> str:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",  # inexpensive + capable; change if you prefer a different model
        messages=[
            {"role": "system", "content": system_role},
            {"role": "user", "content": prompt},
        ],
        temperature=0.5,
        max_tokens=100,
        frequency_penalty=0,
        presence_penalty=0,
    )
    return resp.choices[0].message.content.strip()

def main() -> None:
    print("Welcome to the Chatbot! Type 'quit' to exit.")

    ai_role = "You are a helpful software developer assistant."
    user_input = ""
    chat_history_text = f"{ai_role}\n"

    with open("chat_history.txt", "w", encoding="utf-8") as f:
        f.write(f"{ai_role}\n\n")

    while True:
        user_input = input("User: ")
        if user_input.lower().strip() == "quit":
            break

        # Keep your prompt style if you like
        prompt = f"{chat_history_text}User: {user_input}\nAI:"
        response = ask_gpt(prompt, system_role=ai_role)
        print("AI:", response)

        chat_history_text += f"User: {user_input}\nAI: {response}\n"

        timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        with open("chat_history.txt", "a", encoding="utf-8") as f:
            f.write(f"{timestamp}\nUser: {user_input}\nAI: {response}\n\n")

if __name__ == "__main__":
    main()
