from langchain_ollama import OllamaLLM
from vectorstore.chroma_store import search

llm = OllamaLLM(model="mistral")


def answer_question(question):
    # 1. Retrieve context from vector DB
    results = search(question, k=3)

    # Handle empty results safely
    if not results or "documents" not in results:
        return "No relevant data found in database."

    docs = results["documents"][0]

    context = "\n".join(docs)

    # 2. Build prompt
    prompt = f"""
You are a helpful assistant.
Answer ONLY using the context below.

Context:
{context}

Question:
{question}

If answer is not in context, say "I don't know".
"""

    # 3. Call LLM
    response = llm.invoke(prompt)

    return response