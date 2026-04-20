from typing import List
from sentence_transformers import CrossEncoder
from src.core.models import RetrievedChunk
from src.core.interfaces import Reranker

class RerankerImpl(Reranker):
    def __init__(self, model_name: str):
        self.model = CrossEncoder(model_name)

    def rerank(self, query: str, chunks: List[RetrievedChunk], top_k: int) -> List[RetrievedChunk]:
        pairs = [(query, r.chunk.text) for r in chunks]
        scores = self.model.predict(pairs)

        for chunk, score in zip(chunks, scores):
            chunk.rerank_score = float(score)

        reranked = sorted(chunks, key=lambda x: x.rerank_score, reverse=True)
        return reranked[:top_k]