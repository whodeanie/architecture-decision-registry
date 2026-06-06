REQUIRED = {"id", "title", "status", "owner", "context", "decision", "consequences", "tags"}
VALID_STATUS = {"proposed", "accepted", "superseded", "rejected"}

def validate(decision: dict) -> list[str]:
    errors = [f"missing {field}" for field in sorted(REQUIRED - decision.keys())]
    if decision.get("status") not in VALID_STATUS:
        errors.append("invalid status")
    if not decision.get("consequences"):
        errors.append("consequences must be explicit")
    return errors

def index(decisions: list[dict]) -> dict:
    by_status, by_tag = {}, {}
    for decision in decisions:
        by_status.setdefault(decision["status"], []).append(decision["id"])
        for tag in decision["tags"]:
            by_tag.setdefault(tag, []).append(decision["id"])
    return {"by_status": by_status, "by_tag": by_tag}

def risk_report(decisions: list[dict]) -> list[str]:
    return [d["id"] for d in decisions if d["status"] == "accepted" and "risk" in d["tags"]]
