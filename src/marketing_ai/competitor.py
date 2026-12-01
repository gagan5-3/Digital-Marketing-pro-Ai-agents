"""Compare user-provided feature evidence; never invent market data."""


def compare(own: dict[str, bool], competitors: dict[str, dict[str, bool]]) -> dict:
    if not own or not competitors:
        raise ValueError("Provide own features and at least one competitor")
    for features in [own, *competitors.values()]:
        if not isinstance(features, dict) or any(type(v) is not bool for v in features.values()):
            raise ValueError("Feature values must be booleans")
    rows = {}
    for name, features in competitors.items():
        rows[name] = {
            "gaps": sorted(k for k, v in own.items() if not v and features.get(k) is True),
            "advantages": sorted(k for k, v in own.items() if v and features.get(k) is False),
            "unknown": sorted(own.keys() ^ features.keys()),
        }
    return {"comparisons": rows, "source": "user-supplied feature evidence"}
