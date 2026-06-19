# Group 3 Implementation Checklist

This checklist tracks the implementation progress for Group 3 tasks (Sui Agent + Move Contracts).

## Phase 1: On-Chain Smart Contracts (`move/aura/`)
- [x] Initialize Sui Move package structure under `move/aura/`
- [x] Create `Move.toml` with Sui framework dependencies
- [x] Create `sources/aura.move` smart contract:
  - [x] Implement `AgentWallet` shared object (stores owner, agent, active state, budget ceiling, spent amount, protocol lists, and activity log)
  - [x] Implement ownership capability (`OwnerCap`)
  - [x] Implement `initialize_agent` function (creates and shares `AgentWallet`, returns `OwnerCap`)
  - [x] Implement `execute_action` function with on-chain guards (active check, budget check, protocol allow/blocklist checks)
  - [x] Implement `update_policy` function (allows owner to adjust budget ceiling, allowlists, blocklists)
  - [x] Implement `revoke_agent` function (deactivates the agent instantly)
  - [x] Implement deposit & withdrawal functions
  - [x] Define events for creation, execution, policy updates, and revocation
- [x] Create `tests/aura_tests.move` to verify smart contract behavior:
  - [x] Test successful initialization and deposit
  - [x] Test successful execution within limits
  - [x] Test failure when agent is deactivated (revoked)
  - [x] Test failure when exceeding budget ceiling
  - [x] Test failure when target protocol is blocked or not allowed

## Phase 2: Sui Agent Python SDK (`packages/sui-agent/`)
- [x] Set up `packages/sui-agent/__init__.py` and configure module paths
- [x] Create `packages/sui-agent/wallet.py` (Sui wallet & zkLogin):
  - [x] Simulate zkLogin wallet address derivation and salt/proof management
  - [x] Manage keys and wallet address
  - [x] Track simulated account balance (USDC, SUI)
- [x] Create `packages/sui-agent/ptb.py` (Sui Programmable Transaction Blocks):
  - [x] Implement `PTBBuilder` to compile a `Strategy` (budget, allocations, goal) into structured Sui transaction commands
  - [x] Support mock steps for coin splitting, swapping USDC, depositing to Scallop, depositing to Stable Vault, and allocating to DeepBook
- [x] Create `packages/sui-agent/automation.py` (Agent Wallet Automation):
  - [x] Implement policy pre-check (enforce budget ceiling, allowed protocols list, blocked protocols list, max single allocation percentage)
  - [x] Implement risk check (validate strategy risk score against policy require_approval_above_score threshold)
  - [x] Implement execution flow: pre-check -> PTB build -> sign -> submit -> gas deduction -> update state -> log activity
  - [x] Implement logs writing (persistent activity logs)
  - [x] Implement revocation logic

## Phase 3: Testing & Integration
- [x] Create `packages/sui-agent/test_agent.py` to automate testing:
  - [x] Test standard execution under policy limits
  - [x] Test budget ceiling violation rejection
  - [x] Test blocklisted protocol rejection
  - [x] Test high-risk strategy rejection (approval required)
  - [x] Test execution after revocation rejection
- [x] Extend FastAPI Backend (`apps/api/`):
  - [x] Create `apps/api/routers/agent.py` exposing REST endpoints for frontend integration
  - [x] Register router in `apps/api/main.py`
  - [x] Verify endpoints `/agent/init`, `/agent/policy`, `/agent/execute`, `/agent/status`, `/agent/revoke`, `/agent/logs`
- [x] Perform a full mock run of the end-to-end flow using curl or Python scripts
