"""Create a rule-based editorial brief."""


def brief(topic: str, audience: str) -> dict:
    topic, audience = topic.strip(), audience.strip()
    if not topic or not audience:
        raise ValueError("Topic and audience are required")
    return {
        "topic": topic, "audience": audience,
        "suggested_title": f"{topic}: a practical guide for {audience}",
        "outline": [f"What is {topic}?", f"Why it matters to {audience}",
                    "Step-by-step approach", "Common mistakes", "Next steps"],
        "research_tasks": ["Verify claims with primary sources",
                           "Validate search intent and keyword demand"],
        "call_to_action": "Invite readers to try one practical next step",
    }
