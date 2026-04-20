from dataclasses import dataclass
from typing import Dict, Any, Optional

@dataclass
class Chunk:
    """Represent a chunk (paragraph) of the text"""
    article: int
    paragraph: int
    text: str
    article_title: str = ""
    chapter: int = 0
    chapter_title: str = ""
    section: int = 0
    section_title: str = ""
    embedding: Optional[list] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """convert objet to a json row"""
        return {
            "article": self.article,
            "paragraph": self.paragraph,
            "text": self.text,
            "article_title": self.article_title,
            "chapter": self.chapter,
            "chapter_title": self.chapter_title,
            "section": self.section,
            "section_title": self.section_title,
            "embedding": self.embedding
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Chunk':
        """convert a json row to a chunk object"""
        return cls(**data)

@dataclass
class RetrievedChunk:
    """Represent a chunk retrieved from the search"""
    chunk: Chunk
    score: float
    rerank_score: Optional[float] = None

@dataclass
class QueryResult:
    """Result of a LLM request"""
    query: str
    retrieved_chunks: list[RetrievedChunk]
    context: str
    answer: str