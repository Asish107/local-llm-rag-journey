import streamlit as st
from pypdf import PdfReader
import ollama
import chromadb
import uuid

st.title("⚖️ AI Paralegal Assistant (RAG)")
st.info("Upload a document. The AI will index it into a Vector Database so you can ask specific questions without hallucinations.")

# 1. Initialize ChromaDB in memory (Prevents database locking issues in Streamlit)
if "chroma_client" not in st.session_state:
    st.session_state.chroma_client = chromadb.Client()

uploaded_file = st.file_uploader("Upload Legal Document (PDF)", type=["pdf"])

if uploaded_file is not None:
    # 2. Process PDF only once per upload
    if "processed_file" not in st.session_state or st.session_state.processed_file != uploaded_file.name:
        with st.spinner("Paralegal is reading and indexing the document... this takes a moment."):
            # Clear old data if uploading a new file
            try:
                st.session_state.chroma_client.delete_collection("legal_docs")
            except:
                pass
            st.session_state.collection = st.session_state.chroma_client.create_collection("legal_docs")
            
            reader = PdfReader(uploaded_file)
            
            # Simple chunking: 1 chunk per page
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                if text and len(text.strip()) > 10:
                    # Create Vector Embedding for the page
                    embedding = ollama.embeddings(model="nomic-embed-text", prompt=text)["embedding"]
                    # Save to database
                    st.session_state.collection.add(
                        ids=[str(uuid.uuid4())],
                        embeddings=[embedding],
                        documents=[text],
                        metadatas=[{"page": i+1}]
                    )
            
            st.session_state.processed_file = uploaded_file.name
            st.success("Document successfully indexed into Vector Database!")

    # 3. Chat Interface
    st.write("---")
    st.write("### Interrogate the Document")
    user_query = st.text_input("Ask a specific question about the document:")
    
    if st.button("Ask Paralegal"):
        if user_query:
            with st.spinner("Searching database and drafting response..."):
                # A. RETRIEVAL (Find top 3 most relevant pages)
                query_embedding = ollama.embeddings(model="nomic-embed-text", prompt=user_query)["embedding"]
                results = st.session_state.collection.query(query_embeddings=[query_embedding], n_results=3)
                
                context = ""
                if results["documents"] and len(results["documents"][0]) > 0:
                    context = "\n\n---\n\n".join(results["documents"][0])
                
                # B. STRICT SYSTEM PROMPT
                system_prompt = f"""You are an expert, meticulous paralegal. 
                Your job is to answer the user's question based ONLY on the following extracted document excerpts.
                Do NOT hallucinate. Do not use outside knowledge. 
                If the answer is not in the excerpts, simply say "The provided document does not contain this information."
                Write in a professional, clear, human-like tone, and summarize the relevant points like a paralegal briefing a senior partner.
                
                DOCUMENT EXCERPTS:
                {context}
                """
                
                # C. GENERATION
                response = ollama.chat(
                    model='llama3.2',
                    messages=[
                        {'role': 'system', 'content': system_prompt},
                        {'role': 'user', 'content': user_query}
                    ]
                )
                
                st.write("### Paralegal's Analysis:")
                st.write(response['message']['content'])
                
                # Show sources for transparency (A must for legal tech!)
                with st.expander("View Source Pages used for this answer"):
                    if results["metadatas"] and len(results["metadatas"][0]) > 0:
                        for idx, meta in enumerate(results["metadatas"][0]):
                            st.write(f"- Retrieved from Page {meta['page']}")
