import sys
import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List, Optional

# Ensure packages/sui-agent and root packages folder are in the sys path
agent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "packages", "sui-agent"))
if agent_dir not in sys.path:
    sys.path.insert(0, agent_dir)

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from wallet import SuiWallet
from automation import AgentAutomation
from packages.shared_types.policy import Policy
from packages.shared_types.strategy import Strategy

router = APIRouter(prefix="/agent", tags=["agent"])

# Global state instances for demonstration API reload lifetime
_wallet: Optional[SuiWallet] = None
_automation: Optional[AgentAutomation] = None

class InitRequest(BaseModel):
    seed: str = "aura_seed"
    initial_sui: float = 1000.0
    initial_usdc: float = 5000.0
    budget_ceiling: float = 10000.0

class ExecuteRequest(BaseModel):
    strategy: Strategy
    bypass_risk_check: bool = False

def get_agent_or_raise() -> tuple[AgentAutomation, SuiWallet]:
    global _automation, _wallet
    if _automation is None or _wallet is None:
        raise HTTPException(status_code=400, detail="Agent is not initialized. Call /agent/init first.")
    return _automation, _wallet

@router.post("/init")
async def init_agent(req: InitRequest):
    global _wallet, _automation
    _wallet = SuiWallet(seed=req.seed, initial_sui=req.initial_sui, initial_usdc=req.initial_usdc)
    policy = Policy(max_budget_ceiling=req.budget_ceiling)
    # Using local file name for API logs
    _automation = AgentAutomation(wallet=_wallet, policy=policy, log_file="api_agent_activity.json")
    return {
        "status": "initialized",
        "wallet_address": _wallet.address,
        "policy": _automation.policy.model_dump(),
        "balances": {
            "SUI": _wallet.get_balance("SUI"),
            "USDC": _wallet.get_balance("USDC")
        }
    }

@router.get("/status")
async def get_status():
    automation, wallet = get_agent_or_raise()
    return {
        "active": automation.active,
        "wallet_address": wallet.address,
        "balances": {
            "SUI": wallet.get_balance("SUI"),
            "USDC": wallet.get_balance("USDC")
        },
        "spent_amount": automation.spent_amount,
        "budget_ceiling": automation.policy.max_budget_ceiling,
        "policy": automation.policy.model_dump()
    }

@router.post("/policy")
async def update_policy(policy: Policy):
    automation, _ = get_agent_or_raise()
    automation.update_policy(policy)
    return {
        "status": "policy_updated",
        "policy": automation.policy.model_dump()
    }

@router.get("/policy")
async def get_policy():
    automation, _ = get_agent_or_raise()
    return automation.policy.model_dump()

@router.post("/execute")
async def execute_strategy(req: ExecuteRequest):
    automation, _ = get_agent_or_raise()
    res = automation.execute(req.strategy, bypass_risk_check=req.bypass_risk_check)
    if not res["success"]:
        raise HTTPException(
            status_code=400, 
            detail={
                "message": res["error"],
                "stage": res.get("stage"),
                "risk_score": res.get("risk_score")
            }
        )
    return res

@router.post("/revoke")
async def revoke_agent():
    automation, _ = get_agent_or_raise()
    automation.revoke()
    return {
        "status": "revoked",
        "active": automation.active
    }

@router.get("/logs")
async def get_logs():
    automation, _ = get_agent_or_raise()
    return automation.logs
