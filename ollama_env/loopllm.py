import ollama

print("--- Llama 3.2 Chatroom ---")
print("Type 'exit' to quit the program.\n")

while True:
    # 1. Get user input
    user_prompt = input("You: ")

    # 2. Add an exit condition to break the loop
    if user_prompt.lower() == 'exit':
        print("System: Goodbye!")
        break

    # 3. Send the prompt to the model
    response = ollama.generate(
        model='llama3.2',
        prompt=user_prompt
    )

    # 4. Display the response
    print(f"AI: {response['response']}\n")