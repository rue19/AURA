from packages.shared_types.strategy import Strategy

MOCK_PROTOCOL_RISK = {
    "scallop": 6,
    "stable_vault": 4,
    "deepbook": 18,
    "cetus": 10,
    "turbos": 15,
}

DEFAULT_PROTOCOL_RISK = 30


def calculate_protocol_risk(strategy: Strategy) -> tuple[float, list[str]]:
    warnings: list[str] = []
    total_score = 0.0

    for alloc in strategy.allocations:
        protocol_key = alloc.protocol.lower().replace(" ", "_")
        risk = MOCK_PROTOCOL_RISK.get(protocol_key, DEFAULT_PROTOCOL_RISK)

        if risk > 35:
            warnings.append(f"High protocol risk for {alloc.protocol}.")
        elif risk > 20:
            warnings.append(f"Moderate protocol risk for {alloc.protocol}.")

        total_score += risk * (alloc.percentage / 100)

    score = round(min(max(total_score, 0), 100), 2)
    return score, warnings
