from pydantic import BaseModel


class Intent(BaseModel):
    goal: str
    risk_tolerance: str = "moderate"
    timeframe: str = "6 months"
    budget: float
