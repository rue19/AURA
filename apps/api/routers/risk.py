from fastapi import APIRouter
from packages.shared_types.strategy import Strategy
from packages.guardian_engine.master import calculate_risk
from packages.guardian_engine.schemas import RiskReport

router = APIRouter()


@router.post("/risk", response_model=RiskReport)
async def get_risk(strategy: Strategy) -> RiskReport:
    return calculate_risk(strategy)
