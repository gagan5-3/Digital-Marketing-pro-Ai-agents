"""Local-only REST interface; no automatic cloud calls."""
from typing import Any
import os
from collections import deque
from threading import Lock
from time import monotonic
from starlette.responses import JSONResponse
from fastapi import FastAPI, HTTPException
from . import __version__
from .service import TASKS, execute
from .examples import EXAMPLES

app = FastAPI(title="Digital Marketing AI Agents", version=__version__)

# Global per-process limit, deliberately independent of spoofable client headers.
_limit = int(os.getenv("MARKETING_REQUESTS_PER_MINUTE", "0"))
if _limit < 0:
    raise ValueError("Request limit cannot be negative")
_recent = deque()
_lock = Lock()

@app.middleware("http")
async def limit_analysis(request, call_next):
    if _limit and request.method == "POST":
        with _lock:
            now = monotonic()
            while _recent and now - _recent[0] >= 60:
                _recent.popleft()
            if len(_recent) >= _limit:
                return JSONResponse({"detail": "Analysis rate limit exceeded"}, status_code=429, headers={"Retry-After": "60"})
            _recent.append(now)
    return await call_next(request)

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
