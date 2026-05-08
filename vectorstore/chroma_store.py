import chromadb

# Persistent local DB (creates folder automatically)
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="documents")


# ---------------------------
# ADD DATA TO VECTOR STORE
# ---------------------------
def add_documents(docs):
    """
    docs: list of strings
    """
    if not docs:
        print("⚠️ No documents to add")
        return

    ids = [str(i) for i in range(len(docs))]

    collection.add(
        documents=docs,
        ids=ids
    )

    print(f"✅ Stored {len(docs)} documents in ChromaDB")


# ---------------------------
# SEARCH FUNCTION
# ---------------------------
def search(query, k=3):
    results = collection.query(
        query_texts=[query],
        n_results=k
    )

    return results