import hashlib
from typing import Dict

class SuiWallet:
    def __init__(self, seed: str = "aura_seed", initial_sui: float = 1000.0, initial_usdc: float = 5000.0):
        self.seed = seed
        self._private_key = hashlib.sha256(seed.encode()).hexdigest()
        # Derive a standard-looking address
        self.address = "0x" + hashlib.sha256(self._private_key.encode()).hexdigest()[:40]
        self._balances: Dict[str, float] = {
            "SUI": initial_sui,
            "USDC": initial_usdc
        }
        # zkLogin specific simulated data
        self.zk_salt = ""
        self.zk_proof = ""
        self.zk_provider = ""
        self.zk_subject_id = ""

    def get_balance(self, token: str) -> float:
        return self._balances.get(token.upper(), 0.0)

    def add_balance(self, token: str, amount: float):
        t = token.upper()
        if t not in self._balances:
            self._balances[t] = 0.0
        self._balances[t] += amount

    def deduct_balance(self, token: str, amount: float) -> bool:
        t = token.upper()
        if self.get_balance(t) >= amount:
            self._balances[t] -= amount
            return True
        return False

    def simulate_zk_login(self, provider: str, jwt_token: str, salt: str) -> str:
        """
        Simulate zkLogin wallet address derivation and salt/proof management.
        Derive address from provider, jwt token and salt.
        """
        self.zk_provider = provider
        self.zk_salt = salt
        
        # Extract or simulate a subject ID (sub) from jwt
        self.zk_subject_id = hashlib.md5(jwt_token.encode()).hexdigest()
        
        # Generate a simulated proof
        self.zk_proof = hashlib.sha256(f"{jwt_token}:{salt}".encode()).hexdigest()
        
        # Derive zkLogin address
        input_str = f"{provider}:{self.zk_subject_id}:{salt}"
        self.address = "0x" + hashlib.sha256(input_str.encode()).hexdigest()[:40]
        return self.address
