from packages.shared_types.strategy import Strategy


def translate_allocation(alloc, total_budget: float) -> str:
    amount = round(total_budget * (alloc.percentage / 100), 2)
    protocol = alloc.protocol

    if protocol.lower() in ("deepbook",):
        return f"Allocate ${amount} USDC to {protocol}"
    elif "stable" in protocol.lower():
        return f"Deposit ${amount} USDC into {protocol}"
    else:
        return f"Deposit ${amount} USDC into {protocol}"


def build_swap_step(total_budget: float) -> str:
    return f"Swap {total_budget} USDC"


def build_preview_steps(strategy: Strategy) -> list[str]:
    steps: list[str] = []
    steps.append(build_swap_step(strategy.budget))

    for alloc in strategy.allocations:
        steps.append(translate_allocation(alloc, strategy.budget))

    return steps
