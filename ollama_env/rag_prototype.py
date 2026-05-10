import ollama
import chromadb

# 1. Setup ChromaDB (Local persistent storage)
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="chat_memory")


def add_to_memory(text, message_id):
    """Turns text into a vector and saves it."""
    response = ollama.embeddings(model="nomic-embed-text", prompt=text)
    embedding = response["embedding"]
    collection.add(
        ids=[str(message_id)],
        embeddings=[embedding],
        documents=[text]
    )


def query_memory(query_text, n_results=3):
    """Searches memory for the most relevant past messages."""
    query_embedding = ollama.embeddings(model="nomic-embed-text", prompt=query_text)["embedding"]
    results = collection.query(query_embeddings=[query_embedding], n_results=n_results)
    return "\n".join(results["documents"][0]) if results["documents"] else ""


# --- Main Program ---
counter = 0
print("--- RAG-Powered AI (Infinite Memory) ---")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']: break

    # 2. RETRIEVAL: Find relevant past context
    past_context = query_memory(user_input)

    # 3. AUGMENTATION: Build the prompt with context
    system_prompt = f"""You are a helpful assistant. 
    Use the following snippets of past conversation to help answer:
    ---
    {past_context}
    ---"""

    # 4. GENERATION: Chat with Llama
    response = ollama.chat(
        model='llama3.2',
        messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ]
    )

    ai_reply = response['message']['content']
    print(f"\nAI: {ai_reply}\n")

    # 5. STORAGE: Save this exchange for future retrieval
    add_to_memory(f"User said: {user_input} | AI replied: {ai_reply}", counter)
    counter += 1