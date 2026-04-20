from typing import List, Dict, Any
from src.core.models import Chunk, RetrievedChunk
from src.core.interfaces import ContextBuilder

class ContextBuilderImpl(ContextBuilder):
    def __init__(self, chunks_db: List[Dict[str, Any]]):
        self.chunks_db = chunks_db
    
    def expand_to_full_articles(self, retrieved_paragraphs: List[RetrievedChunk]) -> List[Chunk]:
        """Expand the retrieved paragraphs to include their full articles"""

        # get the article number of every paragraphs retrieved
        articles = {r.chunk.article for r in retrieved_paragraphs}
        full_articles = []
        for chunk_dict in self.chunks_db:
            if chunk_dict["article"] in articles:
                full_articles.append(Chunk.from_dict(chunk_dict))
        
        return full_articles
    
    def build_context(self, chunks: List[Chunk]) -> str:
        """Build the full context with chunks"""
        # Sort chunks based on paragraphs and articles
        chunks = sorted(
            chunks,
            key=lambda c: (c.article, c.paragraph)
        )
        
        context = []
        for c in chunks:
            context.append(
                f"Article {c.article} - {c.article_title}\n"
                f"§{c.paragraph}: {c.text}"
            )
        
        return "\n\n".join(context)
    
    def build_with_expansion(self, results: List[RetrievedChunk]) -> str:
        """build the full context after retrieving the complete articles from the paragraphs"""
        full_articles = self.expand_to_full_articles(results)
        return self.build_context(full_articles)