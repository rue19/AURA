# CONTRIBUTING.md

## RULES

1. Never push directly to `main`.
2. Always create feature branches from your assigned branch.
3. Do not modify shared schemas (`packages/shared-types/`).
4. Do not rename folders.
5. Do not change API contracts without approval.
6. Run tests before pushing.
7. Open PRs into your assigned branch.

## Assigned Ownership

### Group 1
- `apps/web`
- `packages/ai-engine`

### Group 2
- `packages/guardian-engine`
- `apps/api`

### Group 3
- `packages/sui-agent`
- `move/aura`

## Shared Types Are Sacred

`packages/shared-types/` contains the contract between all groups.
Nobody modifies these files without team approval.
