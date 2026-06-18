from pydantic import BaseModel


class AgentConfig(BaseModel):
    wallet_address: str = ""
    network: str = "testnet"
    auto_execute: bool = False
    budget_ceiling: float = 10_000
