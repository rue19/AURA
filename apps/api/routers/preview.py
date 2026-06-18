from fastapi import APIRouter
from packages.shared_types.strategy import Strategy
from packages.guardian_engine.ptb_builder import generate_preview
from packages.guardian_engine.schemas import PTBPreview

router = APIRouter()


@router.post("/preview", response_model=PTBPreview)
async def get_preview(strategy: Strategy) -> PTBPreview:
    return generate_preview(strategy)
