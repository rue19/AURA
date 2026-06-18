Biggest Issue

Current:

sui/
│
packages/
│
├── shared_types
├── guardian_engine
│
apps/
│
├── api
│
├── web

Problem:

You're missing:

ai-engine
sui-agent
move/
docs/

which Groups 1 and 3 need.

RECOMMENDED FINAL REPO STRUCTURE

Create this BEFORE pushing to GitHub.

aura/
│
├── README.md
├── .gitignore
├── .env.example
│
├── docs/
│   ├── architecture.md
│   ├── group1.md
│   ├── group2.md
│   ├── group3.md
│   └── demo.md
│
├── apps/
│   │
│   ├── web/
│   │
│   └── api/
│
├── packages/
│   │
│   ├── shared-types/
│   │
│   ├── ai-engine/
│   │
│   ├── guardian-engine/
│   │
│   └── sui-agent/
│
├── move/
│   │
│   └── aura/
│       ├── sources/
│       └── tests/
│
├── scripts/
│
├── tests/
│
└── docker/
Why This Structure?
Group 1

Works ONLY here:

apps/web

packages/ai-engine

packages/shared-types
Group 2

Works ONLY here:

packages/guardian-engine

apps/api
Group 3

Works ONLY here:

packages/sui-agent

move/aura

Nobody touches anyone else's folders.

Branch Strategy

Tell your teammates:

main

is protected.

Nobody commits directly.

Create:

group1-frontend

group2-guardian

group3-agent

Workflow:

main
│
├── group1-frontend
│
├── group2-guardian
│
└── group3-agent
Rules For Everyone

Create a file:

CONTRIBUTING.md

Put this inside:

# RULES

1. Never push directly to main.

2. Always create feature branches from your assigned branch.

3. Do not modify shared schemas.

4. Do not rename folders.

5. Do not change API contracts without approval.

6. Run tests before pushing.

7. Open PRs into your assigned branch.

8. Assigned ownership:

Group 1
apps/web
packages/ai-engine

Group 2
packages/guardian-engine
apps/api

Group 3
packages/sui-agent
move/aura
Shared Types Are Sacred

Create:

packages/shared-types/

Inside:

intent.py

strategy.py

risk_report.py

policy.py

agent.py

Nobody modifies these without team approval.

These files become your contract.

README.md

Your README should start with:

# AURA

Autonomous Universal Risk-Aware Agent

AURA is a goal-driven autonomous wealth agent built on Sui.

Users express financial goals in natural language.

AURA:

Natural Language
→ Intent Engine
→ Guardian Layer
→ PTB Preview
→ Human Approval
→ Agent Wallet
→ Autonomous Execution

Built for Sui Overflow 2026 Agentic Web Track.

Features

- zkLogin
- DeepBook Orders
- PTBs
- Risk Guardian
- Budget Ceiling
- Activity Logs
- Revocation
GitHub Setup Instructions

Create repo:

mkdir aura
cd aura

git init

Create structure.

Then:

git add .

git commit -m "initial architecture"

git branch -M main

git remote add origin YOUR_REPO_URL

git push -u origin main
After Pushing Main

Create branches:

git checkout -b group1-frontend

git push -u origin group1-frontend
git checkout main

git checkout -b group2-guardian

git push -u origin group2-guardian
git checkout main

git checkout -b group3-agent

git push -u origin group3-agent
What To Tell Your Teammates

Send them:

Clone repo.

Checkout your assigned branch.

Do NOT touch main.

Implement only inside your assigned folders.

Commit frequently.

Push daily.

Open PRs only when your phase is complete.
One More Important Thing

Since this is a hackathon and you're using AI heavily, create this file:

.cursor/rules.md

and put:

Never modify shared-types.

Never change API contracts.

Preserve folder structure.

Use Pydantic models.

Use TypeScript strict mode.

Do not introduce breaking changes.

Ask before modifying interfaces.

This single file will save you HOURS when using Cursor/OpenCode.
