import os
import sys

# Configure module paths so imports resolve correctly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

import unittest
from packages.shared_types.strategy import Strategy, Allocation
from packages.shared_types.policy import Policy
from wallet import SuiWallet
from automation import AgentAutomation

class TestSuiAgent(unittest.TestCase):
    def setUp(self):
        # Setup a clean wallet with 1000 SUI and 5000 USDC
        self.wallet = SuiWallet(seed="test_seed", initial_sui=1000.0, initial_usdc=5000.0)
        
        # Setup a default policy
        self.policy = Policy(
            max_budget_ceiling=1000.0,
            allowed_protocols=["scallop", "stable_vault", "deepbook"],
            blocked_protocols=["dangerous_protocol"],
            max_single_allocation_pct=60.0,
            require_approval_above_score=40.0
        )
        
        # Log file path
        self.log_file = "test_agent_activity.json"
        if os.path.exists(self.log_file):
            os.remove(self.log_file)
            
        self.automation = AgentAutomation(
            wallet=self.wallet,
            policy=self.policy,
            log_file=self.log_file
        )

    def tearDown(self):
        if os.path.exists(self.log_file):
            try:
                os.remove(self.log_file)
            except OSError:
                pass

    def test_standard_execution_under_limits(self):
        strategy = Strategy(
            goal="Grow savings safely",
            budget=500.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="scallop", percentage=40.0),
                Allocation(protocol="stable_vault", percentage=40.0),
                Allocation(protocol="deepbook", percentage=20.0)
            ],
            risk_tolerance="moderate"
        )
        
        res = self.automation.execute(strategy)
        self.assertTrue(res["success"], f"Execution failed: {res.get('error')}")
        self.assertIn("tx_hash", res)
        self.assertEqual(self.automation.spent_amount, 500.0)
        self.assertAlmostEqual(self.wallet.get_balance("SUI"), 500.0 - 0.01) # 1000 - 500 - 0.01 gas

    def test_budget_ceiling_violation_rejection(self):
        # Budget 1200 exceeds policy max_budget_ceiling (1000)
        strategy = Strategy(
            goal="Grow savings aggressively",
            budget=1200.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="scallop", percentage=100.0)
            ],
            risk_tolerance="high"
        )
        
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "pre_check")
        self.assertIn("Exceeds max budget ceiling", res["error"])

    def test_blocklisted_protocol_rejection(self):
        # dangerous_protocol is blocklisted
        strategy = Strategy(
            goal="Grow savings",
            budget=100.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="dangerous_protocol", percentage=100.0)
            ],
            risk_tolerance="moderate"
        )
        
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "pre_check")
        self.assertIn("is blocked", res["error"])

    def test_not_allowed_protocol_rejection(self):
        # unknown_protocol is not in allowed_protocols
        strategy = Strategy(
            goal="Grow savings",
            budget=100.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="unknown_protocol", percentage=100.0)
            ],
            risk_tolerance="moderate"
        )
        
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "pre_check")
        self.assertIn("is not in the allowed protocols list", res["error"])

    def test_allocation_percentage_violation_rejection(self):
        # scallop percentage is 70%, max is 60%
        strategy = Strategy(
            goal="Grow savings",
            budget=100.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="scallop", percentage=70.0),
                Allocation(protocol="stable_vault", percentage=30.0)
            ],
            risk_tolerance="moderate"
        )
        
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "pre_check")
        self.assertIn("exceeds maximum single allocation", res["error"])

    def test_high_risk_strategy_rejection_requiring_approval(self):
        # Enforce a low threshold so it triggers approval flow
        self.policy.require_approval_above_score = 5.0
        self.automation.update_policy(self.policy)
        
        strategy = Strategy(
            goal="High yield farming",
            budget=100.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="scallop", percentage=60.0),
                Allocation(protocol="stable_vault", percentage=40.0)
            ],
            risk_tolerance="high"
        )
        
        # Should fail risk check
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "risk_check")
        self.assertIn("Human approval required", res["error"])
        
        # Test bypass_risk_check = True (approval given)
        res_approved = self.automation.execute(strategy, bypass_risk_check=True)
        self.assertTrue(res_approved["success"])

    def test_execution_after_revocation_rejection(self):
        self.automation.revoke()
        
        strategy = Strategy(
            goal="Grow savings",
            budget=100.0,
            duration="6 months",
            allocations=[
                Allocation(protocol="scallop", percentage=50.0),
                Allocation(protocol="stable_vault", percentage=50.0)
            ],
            risk_tolerance="moderate"
        )
        
        res = self.automation.execute(strategy)
        self.assertFalse(res["success"])
        self.assertEqual(res["stage"], "pre_check")
        self.assertIn("Agent is deactivated", res["error"])

if __name__ == "__main__":
    unittest.main()
