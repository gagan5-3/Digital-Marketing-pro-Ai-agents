"""Offline marketing analysis from user-supplied evidence."""
from .campaigns import _number, _ratio

def social_media(reach, impressions, engagements, followers_start, followers_end):
    reach, impressions, engagements, followers_start, followers_end = map(_number, (reach, impressions, engagements, followers_start, followers_end))
    return {"engagement_rate_by_reach": _ratio(engagements, reach),
            "engagement_rate_by_impressions": _ratio(engagements, impressions),
            "follower_growth_rate": _ratio(followers_end - followers_start, followers_start),
            "limitations": "Supplied totals only; engagement events may include repeat actions."}

def analytics(sessions, engaged_sessions, conversions, revenue):
    sessions, engaged_sessions, conversions, revenue = map(_number, (sessions, engaged_sessions, conversions, revenue))
    if engaged_sessions > sessions:
        raise ValueError("Engaged sessions cannot exceed sessions")
    return {"engagement_rate": _ratio(engaged_sessions, sessions),
            "conversion_events_per_session": _ratio(conversions, sessions),
            "revenue_per_session": _ratio(revenue, sessions),
            "limitations": "Event counts are not unique converting sessions."}

def local_seo(name, address, phone, business_hours, categories, listings_consistent):
    fields = {"name": name, "address": address, "phone": phone, "business_hours": business_hours}
    if any(not isinstance(v, str) for v in fields.values()):
        raise ValueError("Business details must be strings")
    if not isinstance(categories, list) or any(not isinstance(c, str) or not c.strip() for c in categories):
        raise ValueError("Categories must be a list of nonempty strings")
    if not isinstance(listings_consistent, bool):
        raise ValueError("Listing consistency must be boolean")
    missing = [k for k, v in fields.items() if not v.strip()]
    if not categories:
        missing.append("categories")
    actions = ["Complete " + k.replace("_", " ") for k in missing]
    if not listings_consistent:
        actions.append("Review name, address and phone consistency across listings")
    return {"missing_fields": missing, "actions": actions,
            "limitations": "Self-reported listing data; no live ranking or listing verification."}

def strategy(goal, audience, budget, channels):
    if not isinstance(goal, str) or not goal.strip() or not isinstance(audience, str) or not audience.strip():
        raise ValueError("Goal and audience are required")
    budget = _number(budget)
    if not isinstance(channels, list) or not channels or any(not isinstance(c, str) or not c.strip() for c in channels):
        raise ValueError("Provide at least one channel")
    channels = list(dict.fromkeys(c.strip() for c in channels))
    return {"goal": goal.strip(), "audience": audience.strip(), "budget": budget,
            "illustrative_equal_allocation": {c: budget / len(channels) for c in channels},
            "next_steps": ["Define measurable success criteria", "Establish baseline", "Run a small test", "Review results before reallocating"],
            "limitations": "Equal allocation is illustrative, not an optimized media plan."}
