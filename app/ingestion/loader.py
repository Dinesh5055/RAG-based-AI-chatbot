from pathlib import Path
from langchain_community.document_loaders import CSVLoader, Docx2txtLoader, PyPDFLoader, TextLoader

LOADERS = {".pdf": PyPDFLoader, ".docx": Docx2txtLoader, ".txt": TextLoader, ".csv": CSVLoader}

def load_documents(folder: str):
    docs = []
    for path in Path(folder).rglob("*"):
        loader = LOADERS.get(path.suffix.lower())
        if loader:
            docs.extend(loader(str(path)).load())
    return docs
