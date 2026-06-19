from typing import List, Dict, Any
from packages.shared_types.strategy import Strategy

class PTBBuilder:
    @staticmethod
    def build(strategy: Strategy) -> Dict[str, Any]:
        """
        Compiles a Strategy into structured Sui transaction commands (simulated).
        Returns a dict containing:
        - inputs: List[Dict[str, Any]] (Sui transaction inputs, e.g. ObjectIDs, amounts)
        - commands: List[Dict[str, Any]] (structured Sui transaction commands)
        - human_steps: List[str] (human-readable execution steps)
        """
        commands = []
        inputs = []
        human_steps = []
        
        budget = strategy.budget
        # Standard input 0: budget/gas coin input
        inputs.append({"id": "0xGasCoin", "type": "Coin<SUI>", "value": budget})
        
        # Step 1: Split SUI from gas coin for execution
        split_command = {
            "kind": "SplitCoins",
            "coin": "Input(0)",
            "amounts": [budget]
        }
        commands.append(split_command)
        human_steps.append(f"Split {budget} SUI from GasCoin for strategy execution")
        
        # Step 2: Swap SUI to USDC
        swap_command = {
            "kind": "MoveCall",
            "target": "0x2::sui_system::swap_sui_to_usdc",
            "arguments": ["Result(0, 0)"],
            "type_arguments": []
        }
        commands.append(swap_command)
        human_steps.append(f"Swap {budget} SUI to USDC")
        
        # Step 3: For each allocation, split the swapped USDC and call protocol entrypoints
        for alloc in strategy.allocations:
            pct = alloc.percentage
            amount = round(budget * (pct / 100.0), 2)
            protocol = alloc.protocol.lower()
            
            # Split USDC coin for this protocol
            alloc_split = {
                "kind": "SplitCoins",
                "coin": "Result(1, 0)",  # Use the swapped USDC result
                "amounts": [amount]
            }
            commands.append(alloc_split)
            human_steps.append(f"Split {amount} USDC for {alloc.protocol}")
            
            split_idx = len(commands) - 1
            
            if "scallop" in protocol:
                call = {
                    "kind": "MoveCall",
                    "target": "0xScallop::market::deposit",
                    "arguments": [f"Result({split_idx}, 0)"],
                    "type_arguments": ["0x53::usdc::USDC"]
                }
                commands.append(call)
                human_steps.append(f"Deposit {amount} USDC into Scallop")
            elif "stable" in protocol:
                call = {
                    "kind": "MoveCall",
                    "target": "0xStableVault::vault::deposit",
                    "arguments": [f"Result({split_idx}, 0)"],
                    "type_arguments": ["0x53::usdc::USDC"]
                }
                commands.append(call)
                human_steps.append(f"Deposit {amount} USDC into Stable Vault")
            elif "deepbook" in protocol:
                call = {
                    "kind": "MoveCall",
                    "target": "0xDeepBook::clob::place_market_order",
                    "arguments": [f"Result({split_idx}, 0)"],
                    "type_arguments": ["0x53::usdc::USDC"]
                }
                commands.append(call)
                human_steps.append(f"Allocate {amount} USDC to DeepBook")
            else:
                call = {
                    "kind": "MoveCall",
                    "target": f"0x{protocol}::protocol::deposit",
                    "arguments": [f"Result({split_idx}, 0)"],
                    "type_arguments": ["0x53::usdc::USDC"]
                }
                commands.append(call)
                human_steps.append(f"Deposit {amount} USDC into {alloc.protocol}")
                
        return {
            "inputs": inputs,
            "commands": commands,
            "human_steps": human_steps
        }
