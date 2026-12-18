from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app import config
from app.ingestion.chunker import chunk
from app.ingestion.loader import load_documents

def get_store():
    emb = OllamaEmbeddings(model=config.EMBED_MODEL, base_url=config.OLLAMA_URL)
    return Chroma(collection_name="docs", embedding_function=emb,
                  persist_directory=config.CHROMA_DIR)

def ingest():
    chunks = chunk(load_documents(config.DATA_DIR))
    if not chunks:
        print("No documents found in data/")
        return
    store = get_store()
    store.reset_collection()  # full rebuild: no duplicates or stale files
    store.add_documents(chunks)
    print(f"Indexed {len(chunks)} chunks")

if __name__ == "__main__":
    ingest()
