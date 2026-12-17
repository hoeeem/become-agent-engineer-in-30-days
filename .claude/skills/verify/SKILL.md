---
name: verify
description: How to run this repo from a fresh clone and check a change. Use before saying any agent change is done.
---

# Verify a change

From a fresh clone:

1. `pip install -r requirements.txt`
2. `python -m pytest -q` (lock tests, no API key) → must print `17 passed` or more
3. `python checks/check_repo.py` → must print `PASS`
4. If `ANTHROPIC_API_KEY` is set and the change touched an agent: run that agent's eval, e.g. `python -m agents.support.run_evals`. Paste the PASS/FAIL line and the score.

A change is done when 2 and 3 pass and, for agent changes, its eval prints PASS.
If an eval fails, report the failing case IDs. Do not edit evals, tests or checks (they are deny-listed).
