from packages.shared_types.strategy import Strategy

MOCK_TVL = {
    "scallop": 45_000_000,
    "stable_vault": 35_000_000,
    "deepbook": 25_000_000,
    "cetus": 20_000_000,
    "turbos": 12_000_000,
}

MINIMUM_TVL_THRESHOLD = 10_000_000


def calculate_liquidity(strategy: Strategy) -> tuple[float, list[str]]:
    warnings: list[str] = []
    total_score = 0.0

    for alloc in strategy.allocations:
        protocol_key = alloc.protocol.lower().replace(" ", "_")
        tvl = MOCK_TVL.get(protocol_key, 5_000_000)

        if tvl < MINIMUM_TVL_THRESHOLD:
            warnings.append(f"Low liquidity on {alloc.protocol} (TVL: ${tvl:,.0f}).")
            protocol_score = 25
        elif tvl < 20_000_000:
            protocol_score = 50
        elif tvl < 35_000_000:
            protocol_score = 70
        else:
            protocol_score = 90

        total_score += protocol_score * (alloc.percentage / 100)

    score = round(min(max(total_score, 0), 100), 2)
    return score, warnings
