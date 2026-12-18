from langchain_core.tools import tool
from app.rag.retriever import retrieve

@tool
def search_documents(query: str) -> str:
    """Search company documents such as policies, handbooks and manuals."""
    blocks = []
    for d in retrieve(query):
        page = d.metadata.get("page")
        where = d.metadata.get("source", "unknown")
        if page is not None:
            where += f", page {page + 1}"
        blocks.append(f"[Source: {where}]\n{d.page_content}")
    return "\n\n".join(blocks) or "No relevant documents found."
