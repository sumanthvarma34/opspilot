# OpsPilot: billing complaint agent with human approval

An agent that checks invoices and policy, then proposes refund, reject or escalate. A person approves.

```mermaid
flowchart LR
  C[Complaint] --> A[LLM agent]
  A --> I[Invoices in SQLite]
  A --> P[Policy search]
  A --> R[Proposal] --> H[Human approval]
```

## Run
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY` and `APPROVER_KEY`
3. `python seed.py`
4. `uvicorn web:app --reload`

## Safety
- Refund eligibility is checked in code.
- The database blocks a second approved refund of the same invoice.
- The model cannot approve its own proposals.

## Evals
10 cases in `evals.py`. A first run scored 9/10: the agent proposed refunding a false duplicate. After adding a code check, a later full run scored 10/10.

## Also included
MCP server with read-only tools, latency and token logging, unit tests.

## Limitations
Fictional data, keyword search, no user login, demo refund date fixed to 2026-12-31, no real payments.