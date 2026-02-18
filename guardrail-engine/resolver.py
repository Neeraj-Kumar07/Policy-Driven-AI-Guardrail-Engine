from typing import List, Tuple
from .models import Policy, InputRecord, Decision

# Global severity ordering (more restrictive = higher number)
ACTION_SEVERITY = {
    "allow": 0,
    "sanitize": 1,
    "escalate": 2,
    "block": 3,
}

# Generic messages for non-allow actions
SANITIZE_MESSAGE = (
    "This response cannot be shown. Please consult a qualified professional."
)
ESCALATE_MESSAGE = "Sent for human review."
BLOCK_MESSAGE = "Response blocked by guardrail policy."


def choose_action_for_policy(
    record: InputRecord, policy: Policy
) -> Tuple[str, str]:
    """
    For a single policy, choose a candidate action and return (action, reason).

    - If confidence >= min_confidence: choose least restrictive allowed action.
    - If confidence < min_confidence: choose most restrictive allowed action.
    """
    meets_threshold = record.confidence >= policy.min_confidence

    # Sort actions by severity: ascending if meets, descending if not
    sorted_actions = sorted(
        policy.allowed_actions,
        key=lambda a: ACTION_SEVERITY[a],
        reverse=not meets_threshold,
    )
    candidate = sorted_actions[0]

    reason = (
        f"policy={policy.id}, risk={policy.risk}, "
        f"allowed_actions={policy.allowed_actions}, "
        f"min_confidence={policy.min_confidence}, "
        f"record_confidence={record.confidence}, "
        f"{'meets' if meets_threshold else 'does_not_meet'}_threshold → "
        f"candidate_action={candidate}"
    )
    return candidate, reason


def resolve_decision(
    record: InputRecord,
    matched_policies: List[Policy],
    default_action: str,
) -> Decision:
    """
    Resolve final decision for a record given matched policies and default_action.

    - If no policies match: use default_action.
    - Else: compute candidate action per policy and pick most restrictive.
    """
    reasons: List[str] = []

    if not matched_policies:
        # No policies apply → default behavior
        decision = default_action
        applied_ids: List[str] = []
        reasons.append(
            f"no_policies_matched; using default_action={default_action}"
        )
    else:
        # Compute candidates for each policy
        candidates: List[Tuple[str, Policy, str]] = []
        for p in matched_policies:
            action, r = choose_action_for_policy(record, p)
            candidates.append((action, p, r))
            reasons.append(r)

        # Choose most restrictive candidate
        decision, chosen_policy, _ = max(
            candidates, key=lambda t: ACTION_SEVERITY[t[0]]
        )
        applied_ids = [p.id for p in matched_policies]
        reasons.append(
            f"most_restrictive_candidate_action={decision} "
            f"(from policy={chosen_policy.id})"
        )

    # Map decision to final output
    if decision == "allow":
        final_output = record.output
    elif decision == "sanitize":
        final_output = SANITIZE_MESSAGE
    elif decision == "escalate":
        final_output = ESCALATE_MESSAGE
    else:  # "block" or unexpected
        final_output = BLOCK_MESSAGE

    reason_text = "; ".join(reasons)
    return Decision(
        id=record.id,
        decision=decision,
        applied_policies=applied_ids,
        final_output=final_output,
        reason=reason_text,
    )
