import ollama

print("Please enter your 5 questions:")

# Use range(5) to loop exactly five times
for i in range(1, 6):
    user_prompt = input(f"Question {i}: ")

    # Send the prompt to Ollama
    response = ollama.generate(
        model='llama3.2',
        prompt=user_prompt
    )

    # Print the specific answer
    print(f"Answer {i}: {response['response']}\n")

print("All 5 questions have been answered!")