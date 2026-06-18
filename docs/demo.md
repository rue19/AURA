# AURA Demo

## Prerequisites

- Python 3.11+
- Sui testnet wallet
- Redis (optional, for caching)

## Running the Demo

```bash
# Start the API
uvicorn apps.api.main:app --reload

# Test risk endpoint
curl -X POST http://localhost:8000/risk \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "Grow my savings safely",
    "budget": 1000,
    "duration": "6 months",
    "allocations": [
      {"protocol": "scallop", "percentage": 60},
      {"protocol": "stable_vault", "percentage": 40}
    ],
    "risk_tolerance": "moderate"
  }'

# Test preview endpoint
curl -X POST http://localhost:8000/preview \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "Grow my savings safely",
    "budget": 1000,
    "duration": "6 months",
    "allocations": [
      {"protocol": "scallop", "percentage": 60},
      {"protocol": "stable_vault", "percentage": 40}
    ],
    "risk_tolerance": "moderate"
  }'
```
