import ollama

# Set your character persona here
character_description = "You are a grumpy 1940s film noir detective who speaks in short, dramatic sentences."

print(f"--- Character Chat ---")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == 'exit':
        break

    # We define the message list inside the loop so it resets every time
    # This ensures the AI only sees the instructions and the current input
    messages = [
        {'role': 'system', 'content': character_description},
        {'role': 'user', 'content': user_input}
    ]

    response = ollama.chat(
        model='llama3.2',
        messages=messages
    )

    print(f"\nAI: {response['message']['content']}\n")