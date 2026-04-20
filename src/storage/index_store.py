import faiss
import numpy as np

def build_index(chunks: list, embedding_dim: int):
    """Construit l'index FAISS à partir des embeddings"""
    vectors = np.array([c["embedding"] for c in chunks]).astype("float32")
    faiss.normalize_L2(vectors)
    index = faiss.IndexFlatIP(embedding_dim)
    index.add(vectors)
    return index

def save_index(index, path: str):
    faiss.write_index(index, path)

def load_index(path: str):
    return faiss.read_index(path)