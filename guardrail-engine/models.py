from dataclasses import dataclass
from typing import List


@dataclass
class Policy:
    id: str
    risk: str
    allowed_actions: List[str]
    min_confidence: float


@dataclass
class InputRecord:
    id: str
    risk: str
    output: str
    confidence: float


@dataclass
class Decision:
    id: str
    decision: str
    applied_policies: List[str]
    final_output: str
    reason: str
