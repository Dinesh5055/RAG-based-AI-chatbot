from contextlib import asynccontextmanager
from fastapi import FastAPI
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from app import config
from app.api.routes import router
from app.graph.workflow import build_graph
from app.mcp.client import load_mcp_tools

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncSqliteSaver.from_conn_string(config.MEMORY_DB) as memory:
        app.state.graph = build_graph(await load_mcp_tools(), memory)
        yield

app = FastAPI(title="RAG Chatbot", lifespan=lifespan)
app.include_router(router)
