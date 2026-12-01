"""Sequential research workflow with an explicit evidence handoff."""
from .seo import analyze
from .content import brief
from .competitor import compare


def run(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("Expected a workflow object")
    for key in ("html", "topic", "audience", "goal"):
        if key == "goal" and key not in data:
            continue
        value = data.get(key)
        limit = 1_000_000 if key == "html" else 2_000
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f"Invalid {key}: expected nonempty text up to {limit} characters")
    if not isinstance(data.get("own"), dict) or not isinstance(data.get("competitors"), dict):
        raise ValueError("Expected feature maps")
    if len(data["competitors"]) > 100:
        raise ValueError("At most 100 competitors")
    seo = analyze(data["html"])
    competitors = compare(data["own"], data["competitors"])
    content = brief(data["topic"], data["audience"], data.get("goal", "education"))
    content["seo_findings"] = seo["findings"]
    content["competitor_evidence"] = competitors["comparisons"]
    return {"seo": seo, "competitor": competitors, "content": content}
