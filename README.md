# AURA

**Autonomous Universal Risk-Aware Agent**

AURA is a goal-driven autonomous wealth agent built on Sui.

Users express financial goals in natural language.

AURA:

```
Natural Language
  → Intent Engine
    → Guardian Layer
      → PTB Preview
        → Human Approval
          → Agent Wallet
            → Autonomous Execution
```

Built for Sui Overflow 2026 Agentic Web Track.

## Features

- zkLogin
- DeepBook Orders
- PTBs (Programmable Transaction Blocks)
- Risk Guardian
- Budget Ceiling
- Activity Logs
- Revocation

## Project Structure

```
aura/
├── apps/
│   ├── web/          # Frontend (Group 1)
│   └── api/          # Backend API (Group 2)
├── packages/
│   ├── shared-types/ # Shared Pydantic models (Sacred - do not modify)
│   ├── ai-engine/    # AI/NLP engine (Group 1)
│   ├── guardian-engine/ # Risk analysis (Group 2)
│   └── sui-agent/    # Sui wallet agent (Group 3)
├── move/
│   └── aura/         # Move contracts (Group 3)
├── docs/
├── scripts/
├── tests/
└── docker/
```

## Getting Started

```bash
# Clone the repo
git clone <repo-url>
cd aura

# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn apps.api.main:app --reload
```

## Branch Strategy

- `main` — protected, no direct commits
- `group1-frontend` — Group 1 work
- `group2-guardian` — Group 2 work
- `group3-agent` — Group 3 work

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for rules.
