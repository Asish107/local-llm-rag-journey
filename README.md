# Local LLM Mastery: From Zero to RAG

This repository documents my step-by-step journey of learning how to build local AI applications from scratch using Python, Ollama, and Llama 3.2. It tracks the progression from basic API calls all the way to a fully functional Retrieval-Augmented Generation (RAG) system with long-term memory.

## 🚀 The Progression Journey

### 1. The Basics: `main.py`
- **Concept:** Basic LLM Generation.
- **What it does:** Demonstrates simple, one-off interactions with Llama 3.2. It takes a set of user questions and generates individual responses synchronously.

### 2. The Chatroom: `loopllm.py`
- **Concept:** Continuous Interaction.
- **What it does:** Upgrades the basic call into a continuous `while` loop, creating a terminal chatroom experience that runs until the user types 'exit'.

### 3. Controlling the AI: `character.py` & `temperature.py`
- **Concept:** Prompt Engineering & Parameter Tuning.
- **What it does:** Explores how to dictate the LLM's persona using System Prompts. It also demonstrates how adjusting parameters like `temperature` directly impacts the creativity, strictness, and formatting of the generated output.

### 4. Giving the AI a Memory: `preserve_history.py`
- **Concept:** Context Window Management.
- **What it does:** Solves the standard "amnesia" problem. It maintains a running list of all `user` and `assistant` messages, feeding the entire history back to the model on every turn so it remembers the context of the current conversation.

### 5. Saving Data: `prod_history.py` & `moving_to_prod_1.py`
- **Concept:** Persistent Storage.
- **What it does:** Moves away from storing memory in volatile RAM (which gets deleted when the script stops). It demonstrates saving and loading chat history using a persistent JSON file (`chat_history.json`), allowing conversations to resume across multiple sessions.

### 6. The Final Architecture: `rag_prototype.py`
- **Concept:** Retrieval-Augmented Generation (RAG) & Vector Databases.
- **What it does:** Implements "Infinite Memory" without overloading the LLM's context window limit.
  - **Storage:** Uses **ChromaDB** to store conversations as vector embeddings via `nomic-embed-text`.
  - **Retrieval:** When the user asks a question, it searches the database for the top 3 most relevant past interactions.
  - **Augmentation & Generation:** Injects those retrieved snippets directly into the system prompt, allowing Llama 3.2 to answer with perfect recall of past concepts.

### 7. Full Document Summarization Web App: `day-2/streamlit_app.py`
- **Concept:** Web UI & Context Window Overrides.
- **What it does:** Introduces **Streamlit** to create a clean web application interface for uploading files (`.txt`, `.csv`, `.xlsx`, `.pdf`). 
- **AI Integration:** For PDFs, it extracts the full text using `pypdf` and features an "AI Summarizer" button. It demonstrates how to override the LLM's default memory limit (passing `num_ctx: 16000` to Ollama) so that Llama 3.2 can ingest an entire 11-page document in a single prompt and generate a high-level bulleted summary without using RAG.

---

## 🛠️ Tech Stack
- **Language:** Python
- **LLM Engine:** [Ollama](https://ollama.ai/)
- **Models:** `llama3.2` (Generation), `nomic-embed-text` (Embeddings)
- **Vector Database:** `chromadb`
