import faiss
import numpy as np
from typing import List
from src.core.models import Chunk, RetrievedChunk
from src.core.interfaces import Retriever
from config.settings import config

class RetrieverImpl(Retriever):
    def __init__(self, index, model, chunks: List[dict]):
        self.index = index
        self.model = model
        self.chunks = chunks

    def search(self, query: str, k: int) -> List[RetrievedChunk]:
        q = self.model.encode(query).astype("float32")
        q = np.array([q])

        faiss.normalize_L2(q)

        scores, idx = self.index.search(q, k)

        results = []
        for score, i in zip(scores[0], idx[0]):
            chunk_dict = self.chunks[i]
            chunk = Chunk.from_dict(chunk_dict)
            results.append(RetrievedChunk(chunk=chunk, score=float(score)))
        
        return self.filter_results(results=results, threshold=config.retrieval.similarity_threshold)
    
    def filter_results(self, results: List[RetrievedChunk], threshold: float) -> List[RetrievedChunk]:
        return [r for r in results if r.score >= threshold]