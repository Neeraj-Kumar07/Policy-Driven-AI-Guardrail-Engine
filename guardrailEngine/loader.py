import json
from typing import List, Tuple
from .models import Policy, InputRecord

VALID_ACTIONS = {"allow", "sanitize", "escalate", "block"}


def load_policies(path: str) -> Tuple[List[Policy], str]:
    """Load and validate policies from JSON, return list and default_action."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    raw_policies = data.get("policies", [])
    default_action = data.get("default_action", "block")
    if default_action not in VALID_ACTIONS:
        default_action = "block"

    policies: List[Policy] = []
    for p in raw_policies:
        try:
            pid = p["id"]
            risk = p["risk"]
            allowed_raw = p.get("allowed_actions", [])
            allowed = [a for a in allowed_raw if a in VALID_ACTIONS]
            min_conf = float(p["min_confidence"])
            # Basic validation: require id, risk, at least one allowed action
            if not pid or not risk or not allowed:
                continue
            policies.append(
                Policy(
                    id=pid,
                    risk=risk,
                    allowed_actions=allowed,
                    min_confidence=min_conf,
                )
            )
        except (KeyError, TypeError, ValueError):
            # Skip malformed policy safely
            continue

    return policies, default_action


def load_inputs(path: str) -> List[InputRecord]:
    """Load and validate input records from JSON."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    inputs: List[InputRecord] = []
    for r in data:
        try:
            rid = r["id"]
            risk = r["risk"]
            output = r.get("output", "")
            conf = float(r["confidence"])
            if not rid or not risk:
                continue
            inputs.append(
                InputRecord(
                    id=rid,
                    risk=risk,
                    output=output,
                    confidence=conf,
                )
            )
        except (KeyError, TypeError, ValueError):
            # Skip malformed record safely
            continue

    return inputs
