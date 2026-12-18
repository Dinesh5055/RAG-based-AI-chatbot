"""MCP server: database and web tools."""
import sqlite3
from ddgs import DDGS
from mcp.server.fastmcp import FastMCP
from app import config

server = FastMCP("company-tools")

@server.tool()
def get_leave_balance(employee_id: str) -> str:
    """Get the current user's remaining leave days."""
    with sqlite3.connect(f"file:{config.HR_DB}?mode=ro", uri=True) as db:
        row = db.execute("SELECT balance FROM leave WHERE employee_id = ?",
                         (employee_id,)).fetchone()
    return f"{row[0]} days remaining" if row else "Employee not found"

@server.tool()
def web_search(query: str) -> str:
    """Search the public web. Never include private company or employee data."""
    hits = DDGS().text(query, max_results=4)
    return "\n".join(f"{h['title']} ({h['href']}): {h['body']}" for h in hits)

if __name__ == "__main__":
    server.run()  # stdio transport
