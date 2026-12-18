from langchain_core.documents import Document
from app.ingestion.chunker import chunk

def test_chunk_size():
    out = chunk([Document(page_content="word " * 1000)])
    assert len(out) > 1 and all(len(c.page_content) <= 1000 for c in out)
