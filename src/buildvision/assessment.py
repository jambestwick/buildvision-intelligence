"""Auditable construction progress and quality calculations."""
from math import isfinite

def assess_progress(work_packages):
    """Compare verified installed quantity with planned quantity per package."""
    results = []
    for item in work_packages:
        planned, actual = float(item["planned_quantity"]), float(item["verified_quantity"])
        if not isfinite(planned) or not isfinite(actual) or planned <= 0 or actual < 0:
            raise ValueError("quantities must be finite; planned > 0 and verified >= 0")
        ratio = actual / planned
        results.append({"package_id": item["package_id"],
                        "planned_quantity": planned, "verified_quantity": actual,
                        "progress_ratio": min(ratio, 1.0),
                        "variance_ratio": ratio - 1.0,
                        "over_plan": ratio > 1.0})
    return results

def summarize_quality(observations):
    """Count open quality observations by severity; no automated compliance verdict."""
    allowed = {"low", "medium", "high", "critical"}
    counts = {level: 0 for level in allowed}
    open_items = []
    for obs in observations:
        severity = obs["severity"].lower()
        if severity not in allowed:
            raise ValueError(f"unknown severity: {severity}")
        if not obs.get("resolved", False):
            counts[severity] += 1
            open_items.append(obs["observation_id"])
    return {"open_by_severity": counts, "open_observation_ids": sorted(open_items),
            "requires_human_inspection": bool(open_items)}
