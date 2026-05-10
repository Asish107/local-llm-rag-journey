import ollama

# 1. Initialize the memory list OUTSIDE the loop
# This list will grow as you talk
messages = [
    {'role': 'system', 'content': 'You are a helpful assistant who remembers names.'}
]

print("--- Chat with Memory Started ---")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break

    # 2. Add the user's message to the memory
    messages.append({'role': 'user', 'content': user_input})

    # 3. Send the ENTIRE history to the model
    response = ollama.chat(
        model='llama3.2',
        messages=messages
    )

    # 4. Extract the AI's reply
    ai_reply = response['message']['content']
    print(f"\nAI: {ai_reply}\n")

    # 5. Add the AI's reply to memory so it knows what it said last
    messages.append({'role': 'assistant', 'content': ai_reply})
    print(messages)