# AURA Architecture

## Overview

AURA is a goal-driven autonomous wealth agent built on Sui blockchain.

## Flow

```
User Input (Natural Language)
  → Intent Engine (packages/ai-engine)
    → Guardian Layer (packages/guardian-engine)
      → PTB Preview (packages/guardian-engine)
        → Human Approval (apps/web)
          → Agent Wallet (packages/sui-agent)
            → Autonomous Execution (move/aura)
```

## Groups

- **Group 1 (Frontend + AI)**: apps/web, packages/ai-engine
- **Group 2 (Guardian)**: packages/guardian-engine, apps/api
- **Group 3 (Agent + Move)**: packages/sui-agent, move/aura

## Shared Types

All groups communicate via `packages/shared-types/` Pydantic models.
These are the sacred contract — never modify without team approval.
