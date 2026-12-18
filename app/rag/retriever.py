from app.ingestion.embeddings import get_store

def retrieve(query: str, k: int = 4):
    return get_store().similarity_search(query, k=k)
