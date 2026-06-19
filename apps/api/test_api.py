import os
import sys

# Configure module paths
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "packages", "sui-agent")))

import unittest
from fastapi.testclient import TestClient
from apps.api.main import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_risk(self):
        strategy_payload = {
            "goal": "Grow my savings safely",
            "budget": 1000.0,
            "duration": "6 months",
            "allocations": [
                {"protocol": "scallop", "percentage": 60.0},
                {"protocol": "stable_vault", "percentage": 40.0}
            ],
            "risk_tolerance": "moderate"
        }
        response = self.client.post("/risk", json=strategy_payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("overall_score", data)
        self.assertIn("warnings", data)
        self.assertIn("recommendation", data)

    def test_preview(self):
        strategy_payload = {
            "goal": "Grow my savings safely",
            "budget": 1000.0,
            "duration": "6 months",
            "allocations": [
                {"protocol": "scallop", "percentage": 60.0},
                {"protocol": "stable_vault", "percentage": 40.0}
            ],
            "risk_tolerance": "moderate"
        }
        response = self.client.post("/preview", json=strategy_payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("steps", data)
        self.assertIn("summary", data)
        self.assertIn("estimated_apy", data)

    def test_agent_lifecycle(self):
        # Clean potential existing activity log files
        activity_file = "api_agent_activity.json"
        if os.path.exists(activity_file):
            try:
                os.remove(activity_file)
            except OSError:
                pass

        # 1. Accessing status/policy/etc before initialization should return 400
        res = self.client.get("/agent/status")
        self.assertEqual(res.status_code, 400)
        self.assertIn("Agent is not initialized", res.json()["detail"])

        # 2. Initialize the agent
        init_payload = {
            "seed": "api_test_seed",
            "initial_sui": 1500.0,
            "initial_usdc": 3000.0,
            "budget_ceiling": 2000.0
        }
        res = self.client.post("/agent/init", json=init_payload)
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data["status"], "initialized")
        self.assertIn("wallet_address", data)
        self.assertEqual(data["balances"]["SUI"], 1500.0)

        # 3. Check status
        res = self.client.get("/agent/status")
        self.assertEqual(res.status_code, 200)
        status = res.json()
        self.assertTrue(status["active"])
        self.assertEqual(status["spent_amount"], 0.0)
        self.assertEqual(status["budget_ceiling"], 2000.0)

        # 4. Get/Update policy
        res = self.client.get("/agent/policy")
        self.assertEqual(res.status_code, 200)
        policy = res.json()
        self.assertEqual(policy["max_budget_ceiling"], 2000.0)

        new_policy = {
            "max_budget_ceiling": 3000.0,
            "allowed_protocols": ["scallop", "stable_vault"],
            "blocked_protocols": ["cetus"],
            "max_single_allocation_pct": 50.0,
            "require_approval_above_score": 35.0
        }
        res = self.client.post("/agent/policy", json=new_policy)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["policy"]["max_budget_ceiling"], 3000.0)

        # 5. Execute Strategy (within policy)
        strategy = {
            "goal": "Grow savings",
            "budget": 500.0,
            "duration": "6 months",
            "allocations": [
                {"protocol": "scallop", "percentage": 50.0},
                {"protocol": "stable_vault", "percentage": 50.0}
            ],
            "risk_tolerance": "moderate"
        }
        res = self.client.post("/agent/execute", json={"strategy": strategy, "bypass_risk_check": False})
        self.assertEqual(res.status_code, 200)
        exec_res = res.json()
        self.assertTrue(exec_res["success"])
        self.assertIn("tx_hash", exec_res)
        self.assertEqual(exec_res["spent_amount"], 500.0)

        # 6. Execute Strategy (violating allowlist / blocklist)
        strategy_blocked = {
            "goal": "Grow savings with cetus",
            "budget": 100.0,
            "duration": "6 months",
            "allocations": [
                {"protocol": "cetus", "percentage": 100.0}
            ],
            "risk_tolerance": "moderate"
        }
        res = self.client.post("/agent/execute", json={"strategy": strategy_blocked, "bypass_risk_check": False})
        self.assertEqual(res.status_code, 400)
        self.assertIn("is blocked", res.json()["detail"]["message"])

        # 7. Get logs
        res = self.client.get("/agent/logs")
        self.assertEqual(res.status_code, 200)
        logs = res.json()
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0]["budget"], 500.0)

        # 8. Revoke agent
        res = self.client.post("/agent/revoke")
        self.assertEqual(res.status_code, 200)
        self.assertFalse(res.json()["active"])

        # 9. Execute after revoke should fail
        res = self.client.post("/agent/execute", json={"strategy": strategy, "bypass_risk_check": False})
        self.assertEqual(res.status_code, 400)
        self.assertIn("deactivated", res.json()["detail"]["message"])

        # Clean up files
        if os.path.exists(activity_file):
            try:
                os.remove(activity_file)
            except OSError:
                pass

if __name__ == "__main__":
    unittest.main()
