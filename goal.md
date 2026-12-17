# goal.md

## The real situation (edit this to yours)
In 30 days I can sit down with a small business owner, hear "I want something that answers customer emails
and refunds the obvious ones", and build an agent that does it, with:
- the money and data actions locked in code, not in a prompt
- an eval suite that tells us, with a number, whether it works
- a receipt for every run, so we know when it silently stops

## Time
45-60 minutes a day for 30 days. Missed days get skipped, not doubled.

## Tools allowed
- Claude (chat, Claude Code) and the Claude API. Python 3.11+.
- The sources in sources.md. Nothing else is taught as fact.
- Closed-laptop builds (days 7, 14, 21, 28) and the diagnostics: no AI, no docs.

## How a good result is judged
- Code judges what code can judge: `pytest`, `python checks/check_repo.py`, and each agent's run_evals.py.
- rubric.md judges the rest, graded with prompts/grader.md against saved anchors.

## Day 30 proof
1. A public repo with three working agents, each with a lock.md, lock tests and a pass/fail eval suite that passes.
2. The 12 official sample questions from the exam guide, sat under time, with the score logged.
3. Day 30 diagnostic vs day 1, side by side in the README.
