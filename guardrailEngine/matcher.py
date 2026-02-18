from typing import List
from .models import Policy, InputRecord


def match_policies(record: InputRecord, policies: List[Policy]) -> List[Policy]:
    
    return [p for p in policies if p.risk == record.risk]
