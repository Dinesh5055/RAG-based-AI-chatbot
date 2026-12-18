from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    return splitter.split_documents(docs)
