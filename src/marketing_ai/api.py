"""Local-only REST interface; no automatic cloud calls."""
from typing import Any
from fastapi import FastAPI, HTTPException
from . import __version__
from .service import TASKS, execute
from .examples import EXAMPLES

app = FastAPI(title="Digital Marketing AI Agents", version=__version__)

@app.get("/health")
def health():
    return {"status": "ok", "version": __version__}

@app.get("/agents")
def agents():
    return {"agents": list(TASKS)}

@app.get("/agents/{task}/example")
def example(task: str):
    if task not in TASKS:
        raise HTTPException(404, "Unknown agent")
    return EXAMPLES[task]

@app.post("/agents/{task}/run")
def run_agent(task: str, data: dict[str, Any]):
    if task not in TASKS:
        raise HTTPException(404, "Unknown agent")
    try:
        return {"task": task, "evidence": execute(task, data)}
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
        raise HTTPException(422, "Invalid agent input; consult the example") from None

def main():
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
