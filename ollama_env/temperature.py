import ollama

character_description = "You are a very helpful but extremely brief robot."

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit': break

    response = ollama.chat(
        model='llama3.2',
        messages=[
            {'role': 'system', 'content': character_description},
            {'role': 'user', 'content': user_input}
        ],
        options={
            'temperature': 0.2,
            'seed': 123,
            'num_predict': 20,
            'top_k': 20,
        }
    )

    print(f"\nAI: {response['message']['content']}\n")