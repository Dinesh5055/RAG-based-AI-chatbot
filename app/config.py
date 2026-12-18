import os
from dotenv import load_dotenv

load_dotenv()
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3:8b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
API_KEY = os.getenv("API_KEY", "change-me")
DATA_DIR, CHROMA_DIR = "data", "chroma_db"
HR_DB, MEMORY_DB = "hr.db", "memory.db"
