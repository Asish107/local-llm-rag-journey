import ollama
import json
import os

DB_FILE = "/Users/asish/Downloads/chat_history.json"


def load_history():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    # Default state if no file exists
    return [{'role': 'system', 'content': 'You are a helpful production-grade AI.'}]


def save_history(messages):
    with open(DB_FILE, 'w') as f:
        json.dump(messages, f, indent=4)


# --- Main Program ---
messages = load_history()
print(f"--- Session Loaded ({len(messages)} messages in history) ---")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        break

    messages.append({'role': 'user', 'content': user_input})

    response = ollama.chat(model='llama3.2', messages=messages)
    ai_reply = response['message']['content']

    print(f"\nAI: {ai_reply}\n")

    messages.append({'role': 'assistant', 'content': ai_reply})

    # Save after every exchange
    save_history(messages)