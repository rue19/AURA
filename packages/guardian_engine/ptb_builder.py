from packages.shared_types.strategy import Strategy
from packages.guardian_engine.schemas import PTBPreview
from packages.guardian_engine.translator import build_preview_steps
from packages.guardian_engine.preview_generator import estimate_apy, build_summary


def generate_preview(strategy: Strategy) -> PTBPreview:
    steps = build_preview_steps(strategy)
    summary = build_summary(strategy)
    apy = estimate_apy(strategy)

    return PTBPreview(
        steps=steps,
        summary=summary,
        estimated_apy=apy,
    )
