import chromadb

client = chromadb.PersistentClient()
collection = client.get_or_create_collection(name="documents")

def retrieve_chunks(query, n_results=25):
    count = collection.count()
    if count == 0:
        return "No course information available."

    results = collection.query(
        query_texts = [query],
        n_results=n_results
    )
    retrieved_texts = results['documents'][0]
    return "\n---\n".join(retrieved_texts)