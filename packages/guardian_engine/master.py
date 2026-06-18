from packages.shared_types.strategy import Strategy
from packages.guardian_engine.schemas import RiskReport
from packages.guardian_engine.slippage import calculate_slippage
from packages.guardian_engine.liquidity import calculate_liquidity
from packages.guardian_engine.volatility import calculate_volatility
from packages.guardian_engine.concentration import calculate_concentration
from packages.guardian_engine.protocol_risk import calculate_protocol_risk


def _get_recommendation(overall_score: float) -> str:
    if overall_score <= 25:
        return "Safe"
    elif overall_score <= 40:
        return "Moderate"
    elif overall_score <= 70:
        return "High Risk"
    else:
        return "Avoid"


def calculate_risk(strategy: Strategy) -> RiskReport:
    slippage_score, slippage_warnings = calculate_slippage(strategy)
    liquidity_score, liquidity_warnings = calculate_liquidity(strategy)
    volatility_score, volatility_warnings = calculate_volatility(strategy)
    concentration_score, concentration_warnings = calculate_concentration(strategy)
    protocol_score, protocol_warnings = calculate_protocol_risk(strategy)

    overall_score = round(
        (slippage_score * 0.25)
        + (liquidity_score * 0.20)
        + (volatility_score * 0.25)
        + (concentration_score * 0.15)
        + (protocol_score * 0.15),
        2,
    )

    all_warnings = (
        slippage_warnings
        + liquidity_warnings
        + volatility_warnings
        + concentration_warnings
        + protocol_warnings
    )

    if not all_warnings:
        all_warnings.append("No significant risks detected.")

    recommendation = _get_recommendation(overall_score)

    return RiskReport(
        liquidity_score=liquidity_score,
        slippage_score=slippage_score,
        volatility_score=volatility_score,
        concentration_score=concentration_score,
        protocol_score=protocol_score,
        overall_score=overall_score,
        warnings=all_warnings,
        recommendation=recommendation,
    )
