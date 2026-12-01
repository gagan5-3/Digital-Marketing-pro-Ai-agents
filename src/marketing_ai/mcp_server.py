"""Local stdio MCP tools for offline analysis."""
from typing import Any
from mcp.server.fastmcp import FastMCP
from .service import TASKS, execute
from .examples import EXAMPLES

server = FastMCP("Digital Marketing AI Agents")

def _register(task):
    def tool(data: dict[str, Any]) -> dict[str, Any]:
        try:
            return {"task": task, "evidence": execute(task, data)}
        except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
            raise ValueError("Invalid agent input; consult agent_examples") from None
    server.tool(name=task, description=f"Run offline {task} analysis on supplied JSON evidence. No external API calls.")(tool)

for task in TASKS:
    _register(task)

@server.tool()
def agent_examples() -> dict[str, Any]:
    """Return synthetic input examples for all available analysis tools."""
    return EXAMPLES

def main():
    server.run(transport="stdio")
