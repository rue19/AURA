# AURA

GROUP 2

PHASES 4-6

=========================================================
MISSION
=========================================================

Your responsibility:

Guardian Engine

Risk Analysis

PTB Preview

Approval Flow

Human-readable Explanations

DO NOT implement:

Move Contracts

DeepBook execution

Agent Wallet

Scheduler

Execution Engine

zkLogin

Frontend Authentication

Those belong to other groups.

=========================================================
TECH STACK
=========================================================

Python

FastAPI

Pydantic

Gemini/Groq

Redis

=========================================================
DEPENDENCIES
=========================================================

Consume:

POST /strategy

from Group 1.

Never modify Group 1 schemas.

Import types only from

packages/shared-types

=========================================================
FOLDER STRUCTURE
=========================================================

packages/

guardian-engine/

apps/api/

routers/

=========================================================
PHASE 4

GUARDIAN ENGINE

=========================================================

Create

packages/guardian-engine

Files

slippage.py

liquidity.py

volatility.py

concentration.py

protocol_risk.py

master.py

schemas.py

=========================================================
RISK REPORT MODEL
=========================================================

class RiskReport

liquidity_score:float

slippage_score:float

volatility_score:float

concentration_score:float

protocol_score:float

overall_score:float

warnings:list[str]

recommendation:str

=========================================================
SLIPPAGE MODULE
=========================================================

Function

calculate_slippage()

Input

Strategy

Output

score

0-100

Example

Swap size too large

Slippage 7%

Warning

"High slippage expected."

=========================================================
LIQUIDITY MODULE
=========================================================

Function

calculate_liquidity()

Output

score

Example

TVL low

Liquidity score = 82

=========================================================
VOLATILITY MODULE
=========================================================

Function

calculate_volatility()

Output

score

Example

SUI highly volatile

Volatility score = 71

=========================================================
CONCENTRATION MODULE
=========================================================

Function

calculate_concentration()

Output

score

Example

Whales own 70%

Concentration score = 90

=========================================================
PROTOCOL RISK MODULE
=========================================================

Function

calculate_protocol_risk()

Output

score

Example

Utilization high

Protocol score = 63

=========================================================
MASTER ENGINE
=========================================================

master.py

calculate_risk()

Input

Strategy

Output

RiskReport

Example

{
liquidity_score:20,

slippage_score:10,

volatility_score:45,

concentration_score:15,

protocol_score:25,

overall_score:23,

warnings:[

"Moderate volatility"

],

recommendation:

"Safe"
}

=========================================================
API ENDPOINT
=========================================================

POST

/risk

Input

Strategy

Output

RiskReport

=========================================================
PHASE 5

PTB PREVIEW ENGINE

=========================================================

Create

ptb_builder.py

preview_generator.py

translator.py

=========================================================
GOAL
=========================================================

Convert strategy into

human-readable actions.

NO blockchain execution.

Preview only.

=========================================================
INPUT
=========================================================

{
40% Scallop

40% Stable

20% DeepBook
}

=========================================================
OUTPUT
=========================================================

Swap 500 USDC

Deposit 200 USDC into Scallop

Deposit 200 USDC into Stable Vault

Allocate 100 USDC to DeepBook

=========================================================
MODEL
=========================================================

class PTBPreview

steps:list[str]

summary:str

estimated_apy:float

=========================================================
ENDPOINT
=========================================================

POST

/preview

Input

Strategy

Output

PTBPreview

=========================================================
PHASE 6

APPROVAL FLOW

=========================================================

Frontend Components

approval-card.tsx

risk-breakdown.tsx

guardian-warning.tsx

ptb-preview.tsx

=========================================================
SHOW
=========================================================

Expected APY

Protocols used

Budget

Duration

Risk Score

Warnings

PTB Preview

=========================================================
EXAMPLE
=========================================================

Expected APY

7.5%

Liquidity Risk

Low

Volatility Risk

Medium

Protocol Risk

Low

Overall Score

22

=========================================================
WARNING SYSTEM
=========================================================

If score >70

show

DANGER

If score >40

show

MODERATE

Else

SAFE

=========================================================
RECOMMENDATION ENGINE
=========================================================

Safe

Moderate

High Risk

Avoid

=========================================================
EXAMPLE WARNING
=========================================================

High Slippage Detected

Liquidity Low

Price Volatility Moderate

Recommendation

Proceed With Caution

=========================================================
USER ACTIONS
=========================================================

Approve Strategy

Cancel

Modify Goal

=========================================================
IMPORTANT
=========================================================

NO AUTONOMOUS EXECUTION

NO MOVE CONTRACTS

NO DEEPBOOK ORDERS

NO WALLET LOGIC

NO POLICY OBJECTS

=========================================================
ENDPOINTS
=========================================================

POST /risk

Input

Strategy

Output

RiskReport

--------------------------------

POST /preview

Input

Strategy

Output

PTBPreview

=========================================================
INTERFACE CONTRACTS
=========================================================

Group 1 provides

Strategy

Group 3 consumes

RiskReport

PTBPreview

Never change schemas.

=========================================================
MOCK DATA
=========================================================

Use fake calculations.

Do not wait for live data.

Can hardcode

volatility=25

liquidity=15

slippage=10

=========================================================
TEST CASE
=========================================================

Input

Grow $500 conservatively

Strategy

40% Scallop

40% Stable

20% DeepBook

Expected

Risk Score

23

Recommendation

Safe

PTB Preview

Swap 500 USDC

Deposit 200 USDC into Scallop

Deposit 200 USDC into Stable Vault

Allocate 100 USDC into DeepBook

=========================================================
FINAL DELIVERABLE
=========================================================

Guardian Engine

Risk API

PTB Preview API

Approval Components

Human-readable explanations

Beautiful risk UI

No execution logic

Ready for Group 3 integration
