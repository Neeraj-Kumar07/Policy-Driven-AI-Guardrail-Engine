import json
from typing import List
from .loader import load_policies, load_inputs
from .matcher import match_policies
from .resolver import resolve_decision
from .models import Decision


def run_engine(
    policies_path: str,
    inputs_path: str,
    output_path: str,
) -> None:
    """Main orchestration of loading, matching, resolving, and writing output."""
    policies, default_action = load_policies(policies_path)
    records = load_inputs(inputs_path)

    decisions: List[Decision] = []
    for record in records:
        matched = match_policies(record, policies)
        decision = resolve_decision(record, matched, default_action)
        decisions.append(decision)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            [d.__dict__ for d in decisions],
            f,
            indent=2,
            ensure_ascii=False,
        )
