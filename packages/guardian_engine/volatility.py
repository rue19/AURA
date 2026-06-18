from packages.shared_types.strategy import Strategy

MOCK_VOLATILITY = {
    "scallop": 10,
    "stable_vault": 4,
    "deepbook": 22,
    "cetus": 15,
    "turbos": 20,
}

DEFAULT_VOLATILITY = 25


def calculate_volatility(strategy: Strategy) -> tuple[float, list[str]]:
    warnings: list[str] = []
    total_score = 0.0

    for alloc in strategy.allocations:
        protocol_key = alloc.protocol.lower().replace(" ", "_")
        vol = MOCK_VOLATILITY.get(protocol_key, DEFAULT_VOLATILITY)

        if vol > 35:
            warnings.append(f"High volatility detected for {alloc.protocol}.")
        elif vol > 20:
            warnings.append(f"Moderate volatility for {alloc.protocol}.")

        total_score += vol * (alloc.percentage / 100)

    score = round(min(max(total_score, 0), 100), 2)
    return score, warnings
