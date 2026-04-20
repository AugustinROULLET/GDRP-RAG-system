import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class ModelConfig:
    embedding_model: str = "all-MiniLM-L6-v2"
    reranker_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    llm_model: str = "gpt-4.1-mini"

@dataclass(frozen=True)
class RetrievalConfig:
    initial_k: int = 10
    rerank_k: int = 5
    similarity_threshold: float = 0

@dataclass(frozen=True)
class PathConfig:
    gdpr_file: str = "data/raw/gdpr.txt"
    chunks_file: str = "data/processed/chunks.jsonl"
    index_file: str = "data/processed/index.faiss"
    prompt_dir: str = "data/prompts"
    discussions_dir: str = "data/discussions"

@dataclass(frozen=True)
class AppConfig:
    models: ModelConfig = ModelConfig()
    retrieval: RetrievalConfig = RetrievalConfig()
    paths: PathConfig = PathConfig()
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

config = AppConfig()