import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Config:
    # Paths
    PDF_FOLDER: str = "../data/raw"
    PROCESSED_DATA_PATH: str = "../data/processed"

    # Text Processing
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200

    # Retrieval
    TOP_K_DOCUMENTS: int = 5
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # Agent
    MAX_STEPS: int = 6
    VERBOSITY_LEVEL: int = 1

    # API
    HF_TOKEN: Optional[str] = os.getenv("HF_TOKEN")

    MODEL_OPTIONS : str = "Qwen/Qwen2.5-Coder-32B-Instruct"

    def __post_init__(self):
        os.makedirs(self.PDF_FOLDER, exist_ok=True)
        os.makedirs(self.PROCESSED_DATA_PATH, exist_ok=True)