from pydantic import BaseModel


class RiskReport(BaseModel):
    liquidity_score: float
    slippage_score: float
    volatility_score: float
    concentration_score: float
    protocol_score: float
    overall_score: float
    warnings: list[str]
    recommendation: str
