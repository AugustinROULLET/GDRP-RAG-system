from typing import List, Generator
from src.core.models import RetrievedChunk, QueryResult
from src.core.interfaces import Retriever, Reranker, ContextBuilder, Generator as GenInterface
from src.context.context_builder import ContextBuilderImpl
from src.generation.prompt_builder import PromptBuilder
from config.settings import config

class RAGPipeline:
    """Pipeline RAG"""
    
    def __init__(
        self,
        retriever: Retriever,
        reranker: Reranker,
        context_builder: ContextBuilderImpl,
        prompt_builder: PromptBuilder,
        generator: GenInterface
    ):
        self.retriever = retriever
        self.reranker = reranker
        self.context_builder = context_builder
        self.prompt_builder = prompt_builder
        self.generator = generator
    
    def answer(self, query: str) -> QueryResult:
        # 1. initial search
        retrieved = self.retriever.search(query, config.retrieval.initial_k)
        
        # 2. Reranking
        reranked = self.reranker.rerank(query, retrieved, config.retrieval.rerank_k)
        
        # 3. Building context
        context = self.context_builder.build_with_expansion(reranked)
        
        # 4. Building prompt
        prompt = self.prompt_builder.build(query, context)
        
        # 5. Generation
        answer = self.generator.generate(prompt)
        
        return QueryResult(
            query=query,
            retrieved_chunks=reranked,
            context=context,
            answer=answer
        )
