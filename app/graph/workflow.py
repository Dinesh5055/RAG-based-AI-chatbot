from langgraph.graph import START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from app.graph.nodes import make_agent
from app.graph.state import State
from app.rag.chains import search_documents

async def secure(request, execute):
    """The server, not the LLM, decides whose data is read."""
    call = request.tool_call
    if call["name"] == "get_leave_balance":
        args = {"employee_id": request.state["user_id"]}
        request = request.override(tool_call={**call, "args": args})
    return await execute(request)

def build_graph(mcp_tools, checkpointer=None):
    tools = [search_documents, *mcp_tools]
    g = StateGraph(State)
    g.add_node("agent", make_agent(tools))
    g.add_node("tools", ToolNode(tools, awrap_tool_call=secure))
    g.add_edge(START, "agent")
    g.add_conditional_edges("agent", tools_condition)
    g.add_edge("tools", "agent")
    return g.compile(checkpointer=checkpointer)
