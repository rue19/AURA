import json
import os
from typing import Dict, Any, List, Tuple
from packages.shared_types.strategy import Strategy
from packages.shared_types.policy import Policy
from wallet import SuiWallet
from ptb import PTBBuilder
from packages.guardian_engine.master import calculate_risk


class AgentAutomation:
    def __init__(self, wallet: SuiWallet, policy: Policy = None, log_file: str = "agent_activity.json"):
        self.wallet = wallet
        self.policy = policy or Policy()
        self.log_file = log_file
        self.active = True
        self.spent_amount = 0.0
        
        # Load existing state if any, or start clean
        self.logs: List[Dict[str, Any]] = []
        self._load_logs()

    def _load_logs(self):
        if os.path.exists(self.log_file):
            try:
                with open(self.log_file, "r") as f:
                    self.logs = json.load(f)
            except Exception:
                self.logs = []
        else:
            self.logs = []

    def _save_logs(self):
        try:
            with open(self.log_file, "w") as f:
                json.dump(self.logs, f, indent=2)
        except Exception as e:
            print(f"Failed to save logs: {e}")

    def update_policy(self, policy: Policy):
        self.policy = policy

    def revoke(self):
        self.active = False
        # Revoke address on wallet as well (simulate zero address)
        self.wallet.address = "0x0000000000000000000000000000000000000000"

    def pre_check(self, strategy: Strategy) -> Tuple[bool, str]:
        """
        Policy pre-check:
        - Check if agent is active
        - Enforce budget ceiling (strategy.budget + spent_amount <= max_budget_ceiling)
        - Enforce allowed protocols list (if not empty, all strategy protocols must be in it)
        - Enforce blocked protocols list (no strategy protocol can be in it)
        - Enforce max single allocation percentage
        """
        if not self.active:
            return False, "Agent is deactivated (revoked)."

        # Budget check
        if self.spent_amount + strategy.budget > self.policy.max_budget_ceiling:
            return False, f"Exceeds max budget ceiling of {self.policy.max_budget_ceiling}. Current spent: {self.spent_amount}, proposed: {strategy.budget}."

        for alloc in strategy.allocations:
            proto = alloc.protocol.lower()
            
            # Blocklist check
            blocked_lower = [p.lower() for p in self.policy.blocked_protocols]
            if proto in blocked_lower:
                return False, f"Protocol '{alloc.protocol}' is blocked."

            # Allowlist check (if allowlist is not empty)
            if self.policy.allowed_protocols:
                allowed_lower = [p.lower() for p in self.policy.allowed_protocols]
                if proto not in allowed_lower:
                    return False, f"Protocol '{alloc.protocol}' is not in the allowed protocols list."

            # Max single allocation check
            if alloc.percentage > self.policy.max_single_allocation_pct:
                return False, f"Allocation to '{alloc.protocol}' ({alloc.percentage}%) exceeds maximum single allocation of {self.policy.max_single_allocation_pct}%."

        return True, "Pre-check passed."

    def risk_check(self, strategy: Strategy) -> Tuple[bool, str, float]:
        """
        Risk check:
        - Validate strategy risk score against require_approval_above_score threshold
        """
        try:
            report = calculate_risk(strategy)
            score = report.overall_score
            if score > self.policy.require_approval_above_score:
                return False, f"Risk score ({score}) exceeds threshold ({self.policy.require_approval_above_score}). Human approval required.", score
            return True, f"Risk check passed. Score: {score}", score
        except Exception as e:
            return False, f"Risk analysis failed: {str(e)}", 100.0

    def execute(self, strategy: Strategy, bypass_risk_check: bool = False) -> Dict[str, Any]:
        """
        Execution flow:
        1. Pre-check
        2. Risk check (unless bypassed by explicit approval/override)
        3. PTB Build
        4. Sign (simulate)
        5. Submit (simulate) & Gas Deduction
        6. Update state (deduct balance, add spent_amount)
        7. Log activity (write to persistent logs)
        """
        # 1. Pre-check
        passed, msg = self.pre_check(strategy)
        if not passed:
            return {"success": False, "error": msg, "stage": "pre_check"}

        # 2. Risk check
        risk_passed, risk_msg, risk_score = self.risk_check(strategy)
        if not risk_passed and not bypass_risk_check:
            return {"success": False, "error": risk_msg, "stage": "risk_check", "risk_score": risk_score}

        # Check balance in wallet
        if self.wallet.get_balance("SUI") < strategy.budget:
            return {"success": False, "error": f"Insufficient wallet balance. Needed: {strategy.budget} SUI, Available: {self.wallet.get_balance('SUI')} SUI", "stage": "balance_check"}

        # 3. PTB Build
        ptb = PTBBuilder.build(strategy)

        # 4. Sign (simulate)
        signature = f"0x_sig_{self.wallet.address[:6]}..."

        # 5. Submit & Gas Deduction
        # Deduct budget from wallet, plus a small simulated gas fee (0.01 SUI)
        gas_fee = 0.01
        success_deduct = self.wallet.deduct_balance("SUI", strategy.budget + gas_fee)
        if not success_deduct:
            return {"success": False, "error": "Failed to deduct balance.", "stage": "deduction"}

        # 6. Update state
        self.spent_amount += strategy.budget

        # 7. Log activity
        log_entry = {
            "tx_hash": f"0x_tx_{hash(signature + str(self.spent_amount)) & 0xffffffff:08x}",
            "status": "success",
            "budget": strategy.budget,
            "gas_fee": gas_fee,
            "goal": strategy.goal,
            "allocations": [{"protocol": a.protocol, "percentage": a.percentage} for a in strategy.allocations],
            "risk_score": risk_score,
            "steps": ptb["human_steps"],
            "ptb": ptb
        }
        self.logs.append(log_entry)
        self._save_logs()

        return {
            "success": True,
            "tx_hash": log_entry["tx_hash"],
            "spent_amount": self.spent_amount,
            "remaining_balance": self.wallet.get_balance("SUI"),
            "steps": ptb["human_steps"],
            "ptb": ptb
        }
