import ollama
import json
import os

DB_FILE = "chat_history.json"
MAX_HISTORY = 10  # Only keep the last 10 messages (5 exchanges)


def load_history():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return [{'role': 'system', 'content': 'You are a helpful production-grade AI.'}]


def save_history(messages):
    with open(DB_FILE, 'w') as f:
        json.dump(messages, f, indent=4)


def trim_history(messages):
    """
    Keeps the System Prompt + the most recent MAX_HISTORY messages.
    """
    if len(messages) > MAX_HISTORY + 1:
        # Keep the system prompt at index 0
        system_prompt = messages[0]
        # Grab the newest messages from the end
        recent_messages = messages[-MAX_HISTORY:]
        return [system_prompt] + recent_messages
    return messages


# --- Main Program ---
messages = load_history()
print(f"--- Production Chat Started (History Limit: {MAX_HISTORY}) ---")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']: break

    # 1. Add new message
    messages.append({'role': 'user', 'content': user_input})

    # 2. Trim history BEFORE sending to the model
    messages = trim_history(messages)

    # 3. Get AI response
    response = ollama.chat(model='llama3.2', messages=messages)
    ai_reply = response['message']['content']

    print(f"\nAI: {ai_reply}\n")

    # 4. Save AI reply to history
    messages.append({'role': 'assistant', 'content': ai_reply})

    # 5. Persist to disk
    save_history(messages)