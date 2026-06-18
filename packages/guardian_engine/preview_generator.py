from packages.shared_types.strategy import Strategy
from packages.guardian_engine.translator import build_preview_steps

MOCK_APY = {
    "scallop": 8.5,
    "stable_vault": 5.2,
    "deepbook": 12.0,
    "cetus": 9.8,
    "turbos": 7.5,
}

DEFAULT_APY = 6.0


def estimate_apy(strategy: Strategy) -> float:
    total_apy = 0.0
    for alloc in strategy.allocations:
        protocol_key = alloc.protocol.lower().replace(" ", "_")
        apy = MOCK_APY.get(protocol_key, DEFAULT_APY)
        total_apy += apy * (alloc.percentage / 100)
    return round(total_apy, 2)


def build_summary(strategy: Strategy) -> str:
    protocols = [a.protocol for a in strategy.allocations]
    return (
        f"Strategy: {strategy.goal} | "
        f"Budget: ${strategy.budget} | "
        f"Duration: {strategy.duration} | "
        f"Protocols: {', '.join(protocols)}"
    )
