import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings
import pandas as pd

client = chromadb.PersistentClient()

collection = client.get_or_create_collection(
    name = "documents"
)

def chunker(chunk_id, joke):
    searchable_text = (
        f"Joke Category: {joke['category']}\n"
        f"Joke content: {joke['joke']}"
    )
    metadata = {
        "category": joke['category']
    }
    return {
        'id': str(chunk_id),
        'text': searchable_text,
        'metadata': metadata
    }


def add_to_index(chunks):
    collection.add(
        ids = [i.get('id') for i in chunks],
        documents = [i.get('text') for i in chunks],
        metadatas = [i.get('metadata') for i in chunks]
    )
    return

def process_all_jokes():
    jokes_db = pd.read_csv('jokes_db.csv')
    chunks = []
    for index, row in jokes_db.iterrows():
        print(f"adding {row}")
        chunks.append(chunker(index, row))
    add_to_index(chunks)


if __name__=='__main__':
    process_all_jokes()