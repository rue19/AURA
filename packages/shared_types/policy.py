from pydantic import BaseModel


class Policy(BaseModel):
    max_budget_ceiling: float = 100_000
    allowed_protocols: list[str] = []
    blocked_protocols: list[str] = []
    max_single_allocation_pct: float = 60
    require_approval_above_score: float = 40
