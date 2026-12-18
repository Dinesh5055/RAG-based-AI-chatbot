from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel, Field
from app import config

router = APIRouter()

class Chat(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    session_id: str
    user_id: str

@router.post("/chat")
async def chat(body: Chat, request: Request, x_api_key: str = Header("")):
    if x_api_key != config.API_KEY:
        raise HTTPException(401, "Invalid API key")
    result = await request.app.state.graph.ainvoke(
        {"messages": [("user", body.message)], "user_id": body.user_id},
        {"configurable": {"thread_id": f"{body.user_id}:{body.session_id}"},
         "recursion_limit": 10})
    answer = result["messages"][-1].content
    return {"answer": answer.split("</think>")[-1].strip()}