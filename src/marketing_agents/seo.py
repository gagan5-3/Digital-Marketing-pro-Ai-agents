"""Compatibility view of the canonical SEO analyzer."""
from marketing_ai.seo import analyze as _analyze

def analyze(html: str) -> dict:
    result = _analyze(html, allow_empty=True)
    result["title"] = " ".join(result["title"].split())
    result.pop("findings")
    result["issues"] = []
    if not result["title"]:
        result["issues"].append("Missing title")
    if not result["description"].strip():
        result["issues"].append("Missing meta description")
    if result["h1_count"] != 1:
        result["issues"].append("Review H1 structure")
    if result["missing_alt"]:
        result["issues"].append("Review images missing alt attributes")
    return result
