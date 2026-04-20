from datetime import datetime
from pathlib import Path

from src.core.models import QueryResult


def save_discussion(result: QueryResult, output_dir: str):
    """Save discussion as markdown"""
    
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"discussion_{timestamp}.md"
    filepath = Path(output_dir) / filename
    
    with open(filepath, "w", encoding="utf-8") as f:
        # Header
        f.write(f"# GDPR RAG Discussion\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"---\n\n")
        
        # Question
        f.write(f"## Question\n\n")
        f.write(f"{result.query}\n\n")
        
        # Answer
        f.write(f"## Answer\n\n")
        f.write(f"{result.answer}\n\n")
        
        # Sources
        f.write(f"## Sources\n\n")
        for i, chunk in enumerate(result.retrieved_chunks, 1):
            f.write(f"### Source {i}: Article {chunk.chunk.article}, §{chunk.chunk.paragraph}\n\n")
            f.write(f"**Score:** {chunk.score:.3f} | **Rerank Score:** {chunk.rerank_score:.3f}\n\n")
            f.write(f"```\n{chunk.chunk.text}\n```\n\n")
        
        # full context
        f.write(f"## Full Context\n\n")
        f.write(f"```\n{result.context}\n```\n")
    
    print(f"Discussion saved to: {filepath}")
    return filepath
