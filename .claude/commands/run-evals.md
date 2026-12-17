Run the lock tests and the repo check, then report:

1. `python -m pytest -q`
2. `python checks/check_repo.py`
3. If ANTHROPIC_API_KEY is set: `python -m agents.extractor.run_evals`, `python -m agents.support.run_evals`, `python -m agents.research.run_evals`

Report one line per step: PASS/FAIL and the key number. Do not fix anything. Do not edit evals to make them pass.
