from packages.shared_types.strategy import Strategy

MOCK_CONCENTRATION = {
    "scallop": 6,
    "stable_vault": 4,
    "deepbook": 22,
    "cetus": 10,
    "turbos": 15,
}

DEFAULT_CONCENTRATION = 35


def calculate_concentration(strategy: Strategy) -> tuple[float, list[str]]:
    warnings: list[str] = []
    total_score = 0.0

    for alloc in strategy.allocations:
        protocol_key = alloc.protocol.lower().replace(" ", "_")
        concentration = MOCK_CONCENTRATION.get(protocol_key, DEFAULT_CONCENTRATION)

        if concentration > 40:
            warnings.append(f"High concentration risk on {alloc.protocol}. Whales dominate holdings.")
        elif concentration > 25:
            warnings.append(f"Moderate concentration on {alloc.protocol}.")

        total_score += concentration * (alloc.percentage / 100)

    score = round(min(max(total_score, 0), 100), 2)
    return score, warnings
