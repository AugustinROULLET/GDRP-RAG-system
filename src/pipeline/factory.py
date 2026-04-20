import os
from typing import List

from sentence_transformers import SentenceTransformer
from config.settings import config
from src.ingestion.parser import GDPRParser
from src.storage.chunk_store import save_chunks, load_chunks
from src.storage.index_store import build_index, save_index, load_index
from src.retrieval.retriever import RetrieverImpl
from src.retrieval.reranker import RerankerImpl
from src.context.context_builder import ContextBuilderImpl
from src.generation.prompt_builder import PromptBuilder
from src.generation.generator import Generator
from src.pipeline.rag_pipeline import RAGPipeline
from openai import OpenAI

class PipelineFactory:
    def __init__(self, model_name: str):
        self.embedding_model = SentenceTransformer(model_name)

    def create_embeddings(self, chunks: List[dict]):
        """Create embeddings for chunks"""
        for c in chunks:
            c["embedding"] = self.embedding_model.encode(c["text"]).tolist()
        return chunks
    
    def create_pipeline(self, force_rebuild: bool = False):
        """Create the full RAG pipeline"""
        
        index_exists = os.path.exists(config.paths.index_file)
        chunks_exists = os.path.exists(config.paths.chunks_file)
        
        if not force_rebuild and index_exists and chunks_exists:
            print("Loading existing pipeline...")
            return self._load_pipeline()
        else:
            print("Building new pipeline...")
            return self._build_pipeline()
    
    def _build_pipeline(self):
        """Build the pipeline with raw data"""
        
        # 1. Reading GDPR file
        with open(config.paths.gdpr_file, "r", encoding="utf-8") as f:
            text = f.read()
        
        # 2. Parsing chunks
        parser = GDPRParser()
        chunks = parser.parse(text)
        print(f"Parsed {len(chunks)} chunks")
        
        chunks_dict = [c.to_dict() for c in chunks]
        
        # 4. Create embeddings
        chunks_dict = self.create_embeddings(chunks_dict)
        print(f"Created embeddings")
        
        # 5. Build FAISS index
        embedding_dim = len(chunks_dict[0]["embedding"])
        index = build_index(chunks_dict, embedding_dim)
        print(f"Built FAISS index")
        
        # 6. Save data
        save_chunks(chunks_dict, config.paths.chunks_file)
        save_index(index, config.paths.index_file)
        print(f"Saved to disk")
        
        # 7. Création des composants
        reranker = RerankerImpl(config.models.reranker_model)
        retriever = RetrieverImpl(index, self.embedding_model, chunks_dict)
        context_builder = ContextBuilderImpl(chunks_dict)
        prompt_builder = PromptBuilder()
        
        openai_client = OpenAI(api_key=config.openai_api_key)
        generator = Generator(openai_client, config.models.llm_model)
        
        return RAGPipeline(
            retriever=retriever,
            reranker=reranker,
            context_builder=context_builder,
            prompt_builder=prompt_builder,
            generator=generator
        )
    
    def _load_pipeline(self):
        """load pipeline with existing data"""
        
        # 1. load chunks
        chunks_dict = load_chunks(config.paths.chunks_file)
        print(f"Loaded {len(chunks_dict)} chunks")
        
        
        # 3. load FAISS index
        index = load_index(config.paths.index_file)
        print(f"Loaded FAISS index")
        
        # 4. create RAG components
        reranker = RerankerImpl(config.models.reranker_model)
        retriever = RetrieverImpl(index, self.embedding_model, chunks_dict)
        context_builder = ContextBuilderImpl(chunks_dict)
        prompt_builder = PromptBuilder()
        
        openai_client = OpenAI(api_key=config.openai_api_key)
        generator = Generator(openai_client, config.models.llm_model)
        
        return RAGPipeline(
            retriever=retriever,
            reranker=reranker,
            context_builder=context_builder,
            prompt_builder=prompt_builder,
            generator=generator
        )