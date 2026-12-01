"""Sequential research workflow with an explicit evidence handoff."""
from .seo import analyze
from .content import brief
from .competitor import compare


def run(data: dict) -> dict:
    seo = analyze(data["html"])
    competitors = compare(data["own"], data["competitors"])
    content = brief(data["topic"], data["audience"], data.get("goal", "education"))
    content["seo_findings"] = seo["findings"]
    content["competitor_evidence"] = competitors["comparisons"]
    return {"seo": seo, "competitor": competitors, "content": content}
