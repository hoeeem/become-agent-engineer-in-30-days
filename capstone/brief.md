# Capstone brief (day 30)

## The ask
Ship a public GitHub repo with three working AI agents that an employer or client can run, break and check.

## Constraints
- Plain Python + the Claude API for the agents. No agent framework.
- Every agent has a lock.md: job, lock, receipt, eval.
- Every action that writes, spends or deletes is checked in code and covered by a test that tries to get round it.
- No real customer data. No real payment rails. Made-up data only.
- CLAUDE.md under 200 lines. mistakes.md under 200 lines.

## Acceptance criteria (all must be true)
1. `pytest` passes with no API key (the lock tests).
2. `python checks/check_repo.py` prints PASS.
3. Each `python -m agents.<name>.run_evals` prints PASS with your key, and the README shows the output of the last run.
4. GitHub Actions runs 1 and 2 on every push (green badge in the README).
5. README has: what each agent does, its lock, how to run it, the eval results, and "Day 1 vs day 30".
6. Official sample questions (exam guide [S1]) sat under time: score and buckets logged.
7. A 2-3 minute demo video: one agent working, one lock firing, one eval run.

## Two outside checks
- **Automated:** the three eval suites and the lock tests. Code decides, not you.
- **Exam-shaped:** the 12 official sample questions. If your employer is a Claude Partner Network member,
  the real CCAR-F exam is the optional third check.

## How to show it
- Pin the repo. Put the badge, the receipts and the demo video at the top of the README.
- Post the thread: one screenshot of a lock refusing an "admin override", one of an eval PASS.
