from pydantic import BaseModel


class Allocation(BaseModel):
    protocol: str
    percentage: float


class Strategy(BaseModel):
    goal: str
    budget: float
    duration: str
    allocations: list[Allocation]
    risk_tolerance: str = "moderate"
