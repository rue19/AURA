# Group 2 — Guardian Engine + API

## Ownership

- `packages/guardian-engine/` — Risk analysis modules
- `apps/api/` — FastAPI backend

## Responsibilities

- Risk scoring (slippage, liquidity, volatility, concentration, protocol)
- PTB preview generation
- Human-readable transaction explanations
- API endpoints: POST /risk, POST /preview

## Tech Stack

- Python / FastAPI
- Pydantic
- Redis (caching)
