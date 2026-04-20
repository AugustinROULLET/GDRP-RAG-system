from abc import ABC, abstractmethod
from typing import List
from src.core.models import Chunk, RetrievedChunk, QueryResult

class Encoder(ABC):
    @abstractmethod
    def encode(self, texts: List[str]) -> List[list]:
        pass

class Retriever(ABC):
    @abstractmethod
    def search(self, query: str, k: int) -> List[RetrievedChunk]:
        pass

class Reranker(ABC):
    @abstractmethod
    def rerank(self, query: str, chunks: List[RetrievedChunk], top_k: int) -> List[RetrievedChunk]:
        pass

class ContextBuilder(ABC):
    @abstractmethod
    def build_context(self, chunks: List[Chunk]) -> str:
        pass

class Generator(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass