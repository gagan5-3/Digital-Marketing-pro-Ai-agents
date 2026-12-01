"""Compare observable on-page signals, not estimated rankings."""
from .seo import analyze


def compare(own_html: str, competitor_html: str) -> dict:
    own, rival = analyze(own_html), analyze(competitor_html)
    return {"own": own, "competitor": rival,
            "opportunities": [issue for issue in own["issues"]
                              if issue not in rival["issues"]],
            "limitations": "HTML signals only; no traffic or ranking data."}
