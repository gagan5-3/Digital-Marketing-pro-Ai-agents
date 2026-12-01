"""Shared task dispatch for CLI and dashboard."""
from .seo import analyze
from .content import brief
from .competitor import compare
from .workflow import run

def execute(task, data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    if task == "workflow":
        return run(data)
    handlers = {"seo": analyze, "content": brief, "competitor": compare}
    if task not in handlers:
        raise ValueError("Unknown task")
    return handlers[task](**data)
