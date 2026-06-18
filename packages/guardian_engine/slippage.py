from packages.shared_types.strategy import Strategy

SLIPPAGE_THRESHOLDS = {
    "high_swap_ratio": 0.3,
    "max_slippage_pct": 7.0,
}


def calculate_slippage(strategy: Strategy) -> tuple[float, list[str]]:
    warnings: list[str] = []
    total_budget = strategy.budget

    max_allocation_pct = max(a.percentage for a in strategy.allocations) / 100
    swap_ratio = max_allocation_pct

    base_slippage = 5.0
    if swap_ratio > SLIPPAGE_THRESHOLDS["high_swap_ratio"]:
        penalty = (swap_ratio - SLIPPAGE_THRESHOLDS["high_swap_ratio"]) * 10
        base_slippage += penalty
        warnings.append("High slippage expected.")

    for alloc in strategy.allocations:
        if alloc.percentage > 60:
            base_slippage += 3
            warnings.append(f"Large allocation to {alloc.protocol} may cause price impact.")

    score = min(max(base_slippage, 0), 100)
    return round(score, 2), warnings
