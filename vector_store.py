import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


model = SentenceTransformer("all-MiniLM-L6-v2")


def create_vector_store(chunks):
    if not chunks:
        raise ValueError("No chunks available for vector store.")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = embeddings.astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index, chunks


def search_vector_store(index, chunks, query, top_k=3):
    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = query_embedding.astype("float32")

    distances, positions = index.search(
        query_embedding,
        min(top_k, len(chunks))
    )

    results = []

    for distance, position in zip(distances[0], positions[0]):
        results.append({
            "chunk": chunks[position],
            "distance": float(distance)
        })

    return results