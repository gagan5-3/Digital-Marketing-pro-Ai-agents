"""Offline marketing metrics calculated from supplied campaign totals."""
import math

def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError("Metrics must be finite nonnegative numbers")
    return value

def _ratio(a, b):
    return a / b if b else None

def campaign(impressions, clicks, spend, conversions, revenue):
    impressions, clicks, spend, conversions, revenue = map(_number, (impressions, clicks, spend, conversions, revenue))
    if clicks > impressions:
        raise ValueError("Clicks cannot exceed impressions in this simplified model")
    return {"ctr": _ratio(clicks, impressions), "cpc": _ratio(spend, clicks),
            "cpa": _ratio(spend, conversions), "roas": _ratio(revenue, spend),
            "conversion_rate": _ratio(conversions, clicks),
            "limitations": "Supplied totals only; ratios are fractions, not percentages. Zero denominators return null."}

def email(delivered, unique_opens, unique_clicks, unsubscribes):
    delivered, unique_opens, unique_clicks, unsubscribes = map(_number, (delivered, unique_opens, unique_clicks, unsubscribes))
    if max(unique_opens, unique_clicks, unsubscribes) > delivered:
        raise ValueError("Unique event counts cannot exceed deliveries")
    return {"open_rate": _ratio(unique_opens, delivered), "click_rate": _ratio(unique_clicks, delivered),
            "unsubscribe_rate": _ratio(unsubscribes, delivered),
            "limitations": "Open tracking can be distorted by privacy features."}
