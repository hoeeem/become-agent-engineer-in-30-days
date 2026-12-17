# Agent 3: research agent with optional subagents (week 3, hardest)

**JOB:** answer a question from docs/ only, with a [file.md] citation on every claim, or say UNKNOWN.

**LOCK (in code):**
- Read-only, docs/ only, plain .md filenames only. No web, shell or write tool.
- A shared ReadBudget: 12 reads across the coordinator and all subagents.
- Max 3 subagents, used only when a question splits into separate topics (forced delegation cost ~55% more
  with no gain in Anthropic's Dec 2026 tests). Turn caps: lead agent 6, each subagent 5. The agent is told all limits.
- A subagent that stops at its cap returns a structured error, never an empty "nothing found".

**RECEIPT:** `... | Reads n | Subagents n`

**EVAL (run_evals.py):**
- Hard fail: any citation to a file that doesn't exist.
- PASS: zero hard fails and ≥ 7/8 questions right (must cite a gold doc and include the key facts;
  the unanswerable question must start with UNKNOWN and cite nothing).
