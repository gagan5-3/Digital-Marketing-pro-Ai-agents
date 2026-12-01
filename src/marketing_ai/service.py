"""Shared task dispatch for CLI and dashboard."""
from .seo import analyze
from .content import brief
from .competitor import compare
from .workflow import run
from .campaigns import campaign, email
from .expansion import social_media, analytics, local_seo, strategy

HANDLERS = {"seo": analyze, "content": brief, "competitor": compare,
            "google_ads": campaign, "meta_ads": campaign, "email": email,
            "social_media": social_media, "analytics": analytics,
            "local_seo": local_seo, "strategy": strategy}
TASKS = (*HANDLERS, "workflow")

def execute(task, data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    if task == "workflow":
        return run(data)
    if task not in HANDLERS:
        raise ValueError("Unknown task")
    return HANDLERS[task](**data)
