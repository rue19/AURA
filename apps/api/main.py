from fastapi import FastAPI
from apps.api.routers.risk import router as risk_router
from apps.api.routers.preview import router as preview_router
from apps.api.routers.agent import router as agent_router

app = FastAPI(title="AURA Guardian API", version="1.0.0")

app.include_router(risk_router)
app.include_router(preview_router)
app.include_router(agent_router)


@app.get("/health")
async def health():
    return {"status": "ok"}

