# RAG-based AI Chatbot (Company Assistant)

A local-first RAG chatbot built around a single LangGraph agent. It answers questions from your own documents, looks up employee leave balances from an HR database, and can search the web. Everything runs on your machine with Ollama, so no data has to leave it.

> **Status:** working prototype. Docker, streaming and real authentication are planned (see [Roadmap](#roadmap)).

## Features

- **Document Q&A (RAG):** searches your documents in ChromaDB and answers with the source file named.
- **Leave balance lookup:** reads an SQLite HR database through an MCP server. The employee ID is injected on the server, so users cannot read someone else's balance by typing another ID in their question.
- **Web search:** DuckDuckGo search (`ddgs`) exposed as an MCP tool.
- **Chat memory:** conversations are saved per user and session in SQLite (`AsyncSqliteSaver`).
- **API key protection:** the `/chat` endpoint requires an `x-api-key` header.
- **Local models:** LLM and embeddings run through Ollama.

## How it works

One LangGraph agent decides which tool to call for each question:

| Tool | What it does | Backed by |
|---|---|---|
| `search_documents` | Retrieves relevant chunks from your documents | ChromaDB + `nomic-embed-text` |
| `get_leave_balance` | Returns the remaining leave days for the current user | SQLite `hr.db`, via MCP |
| `web_search` | Searches the web | `ddgs`, via MCP |

```
Streamlit UI  ->  FastAPI (/chat)  ->  LangGraph agent  ->  Ollama (LLM)
                                            |
                         +------------------+------------------+
                         |                  |                  |
                  search_documents   get_leave_balance     web_search
                    (ChromaDB)        (MCP + hr.db)        (MCP + ddgs)
```

## Tech stack

- Python 3.13
- LangChain, LangGraph
- MCP: FastMCP and `langchain-mcp-adapters`
- ChromaDB (vector store)
- Ollama (local LLM and embeddings)
- FastAPI (backend), Streamlit (UI)

## Project structure

```
rag-chatbot/
├── app/
│   ├── config.py            # settings loaded from .env
│   ├── main.py              # FastAPI app entry point
│   ├── ingestion/
│   │   ├── loader.py        # load documents
│   │   ├── chunker.py       # split into chunks
│   │   └── embeddings.py    # embedding model
│   ├── rag/
│   │   ├── retriever.py     # Chroma retriever
│   │   └── chains.py
│   ├── graph/
│   │   ├── state.py         # agent state
│   │   ├── nodes.py         # LLM node and settings
│   │   └── workflow.py      # LangGraph workflow
│   ├── mcp/
│   │   ├── client.py        # MCP client
│   │   └── tools.py         # MCP tools (leave balance, web search)
│   └── api/
│       └── routes.py        # /chat endpoint
├── ui/
│   └── streamlit_app.py     # chat UI
├── data/                    # your documents
├── tests/
├── seed_db.py               # creates the demo HR database
└── .env                     # local settings (not committed)
```

## Getting started (Windows)

### Prerequisites

- Python 3.13
- [Ollama](https://ollama.com/download)
- Git

### 1. Clone and create a virtual environment

```powershell
git clone https://github.com/Dinesh5055/RAG-based-AI-chatbot.git
cd RAG-based-AI-chatbot
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Download the models

```powershell
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

### 3. Create the `.env` file

Create a file named `.env` in the project root:

```
LLM_MODEL=llama3.2:3b
EMBED_MODEL=nomic-embed-text
API_KEY=change-me
```

Use your own value for `API_KEY`. The UI reads the same `API_KEY` from `.env`.

### 4. Create the demo HR database

```powershell
python seed_db.py
```

This creates sample employees: **E001** has 12 leave days and **E002** has 7.

### 5. Add your documents and ingest them

Put your files in the `data/` folder and run the ingestion step so they are stored in ChromaDB.

<!-- TODO: add the exact ingestion command here -->

### 6. Start the backend

```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 7. Start the UI (in a second terminal)

```powershell
.venv\Scripts\activate
streamlit run ui/streamlit_app.py
```

Open the address Streamlit prints (usually http://localhost:8501).

## Using it

- Type an employee ID (for example `E001` or `E002`) in the sidebar box **Employee ID (demo only)**. The chat resets when you change it.
- Ask: `What is my leave balance?` The answer uses the ID from the sidebar.
- Ask about your documents, for example the annual leave policy. The answer names the source file.

## Configuration

| Variable | Purpose | Example |
|---|---|---|
| `LLM_MODEL` | Ollama chat model | `llama3.2:3b` |
| `EMBED_MODEL` | Ollama embedding model | `nomic-embed-text` |
| `API_KEY` | Key required in the `x-api-key` header | `change-me` |

Never commit `.env`. It is listed in `.gitignore`.

## Performance notes

This was developed on a PC **without a GPU**, so Ollama runs 100% on CPU. Settings that made a measurable difference:

| Change | Effect |
|---|---|
| Switch from `qwen3:4b` to `llama3.2:3b` | Tool calling works reliably, much faster on CPU |
| `num_ctx=4096` (down from 8192) | Smaller memory use, faster replies |
| `keep_alive="30m"` | Model stays loaded between questions |
| `num_predict=400` | Caps answer length |
| `reasoning=False` | Skips the model's thinking output |

With these settings, a leave balance question went from about 60 seconds to about 6 seconds on CPU.

Models smaller than 3B tend to skip tools or invent arguments, so `llama3.2:3b` is the practical minimum for the agent.

## Security notes

- The employee ID is sent by the UI and injected into the leave tool on the server. It is not read from the question text.
- The **Employee ID** sidebar box is for demos only. Anyone who can call the API with the key can claim any ID. Replace it with real login (see Roadmap) before using real data.
- Keep `API_KEY` secret and change the default.

## Roadmap

- [ ] Streaming responses so answers appear as they are generated
- [ ] Docker and `docker-compose` for the API and UI
- [ ] Optional hosted or GPU model through a single `get_llm()` switch
- [ ] Real login (SSO / JWT) instead of the demo ID box
- [ ] Real HR database
- [ ] Loading real company documents
- [ ] More tests

## License

Add a license file (for example MIT) before sharing the project publicly.
