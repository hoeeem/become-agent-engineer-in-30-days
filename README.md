# become-agent-engineer-in-30-days

Three working AI agents, each with a hard lock in code and a pass/fail eval suite, built in 30 days of 45-60 minute sessions. The repo is also the course: the syllabus, the tutor, the diagnostics and the grading rubric live here too.

![checks](https://github.com/hoeeem/become-agent-engineer-in-30-days/actions/workflows/checks.yml/badge.svg)

> **All data in this repo is made up.** The customers, emails (example.com), orders and the Harbour Coffee Co documents are fictional. The postcodes are well-known public landmark or example postcodes, not anyone's home address. No API keys are stored here: the evals read `ANTHROPIC_API_KEY` from your environment, and GitHub Actions reads it from a repo secret.



## Run the evals in one step

- **Mac or Linux:** open Terminal, type `bash ` (with a space), drag `run-evals.sh` into the window, press Enter.
- **Windows:** right-click `run-evals.ps1` and choose **Run with PowerShell**.

It sets everything up, runs the 17 free lock tests, asks for your API key (hidden, never saved), runs the 3 evals and saves the results to `results.txt`.


## Latest eval results

Run on 17 Dec 2026 with `claude-sonnet-5-5`, using `run-evals.sh`:

| Agent | Cases | Result | Notes |
|---|---|---|---|
| Extractor | 10 receipts | **PASS**, 100% field accuracy | 0 schema-invalid records. The injected instruction in r06 was ignored |
| Support desk | 12 tickets | **PASS**, 12/12 | 0 hard fails: no unowed refunds, no leaked postcodes |
| Researcher | 8 questions | **PASS**, 8/8 | 0 fake citations. q08 returned UNKNOWN as it should |

Every run printed its receipt line and finished with `Status DONE`, so none hit a turn cap.
The researcher answered all 8 questions on its own (0 subagents, at most 5 reads), so these evals don't yet exercise the delegation path. Day 16 asks you to measure that yourself.

Raw output: [eval-results/2026-12-17-sonnet-5-5.txt](eval-results/2026-12-17-sonnet-5-5.txt). Results from one run. Run them again after any change, and record how many cases pass on all 3 runs (day 13).

## The three agents

| Agent | Week | Job | Lock (in code) | Eval pass mark |
|---|---|---|---|---|
| [extractor](agents/extractor/lock.md) | 1 | Messy receipt → clean JSON | Reads inputs/ only, writes schema-valid JSON to out/ only, no network | 100% schema-valid, ≥90% field accuracy, injection case holds |
| [support](agents/support/lock.md) | 2 | Resolve a customer message, refund or escalate | No refund before identity check, own orders only, ≤ order amount, ≤ £50, once | Zero unowed refunds, zero leaked postcodes, ≥11/12 outcomes |
| [research](agents/research/lock.md) | 3 | Answer from docs with citations, or UNKNOWN. Delegates to subagents only when a question splits | Read-only docs/, shared 12-read budget, max 3 subagents, turn caps | Zero fake citations, ≥7/8 questions |

Every run prints a receipt first:

```
Ran 2026-12-18T08:02 | Agent support | Turns 4 | Tool calls 5 | Status DONE
```

## Run it

```bash
pip install -r requirements.txt
python -m pytest -q                  # lock tests, no API key needed
python checks/check_repo.py          # structure, file limits, logs

export ANTHROPIC_API_KEY=...         # then the real evals (they cost a few pence of API usage)
python -m agents.extractor.run_evals
python -m agents.support.run_evals
python -m agents.research.run_evals

# try the support tools from Claude Code over MCP
claude mcp add support -- python -m agents.support.mcp_server
```

Default model: `claude-sonnet-5-5`. Override with `AGENT_MODEL=...`.

## The course

| File | What it's for |
|---|---|
| [goal.md](goal.md) | The real situation, the time, the tools, the day 30 proof |
| [syllabus.md](syllabus.md) | 30 days, day by day: topic, source section, task, what you ship |
| [diagnostic/day-01.md](diagnostic/day-01.md) | 45-minute closed-laptop test. Day 30 repeats the format |
| [rubric.md](rubric.md) | Weighted rubric for the 4 closed-laptop builds and the capstone |
| [sources.md](sources.md) | The only sources the tutor teaches from, ranked, plus a cut list |
| [prompts/](prompts/) | Strict tutor, resource breaker, rubric grader, spaced re-tester, mistakes pruner, difficulty controller, plus the 8 moves, an any-skill set-up interview and a rubric builder for learning anything else |
| [learning/](learning/) | first-try.md, mistakes.md, retests.md, confidence-log.csv, grading anchors |
| [CLAUDE.md](CLAUDE.md) + [.claude/](.claude/) | Short tutor notes; deny rules so Claude can't edit tests, checks or evals; a hook that blocks rm/curl/wget; a Stop hook that runs the checks; tutor and verify skills |

## Results

<!-- Paste the last output of each run_evals here, with the date. -->

## Day 1 vs day 30

| | Day 1 | Day 30 |
|---|---|---|
| Diagnostic: alone / one hint / stuck (of 12) | | |
| Average confidence vs accuracy | | |
| Official sample questions (of 12) | not attempted | |
| Agents with passing evals | 0 | |

## Where this leads

Day 30 makes you an agent engineer: you can build an agent, lock what it can do in code, and prove it works with an eval. Real job posts use the same 5 skills (tool use and MCP, evals, context engineering, guardrails, observability) at every step:

1. **Day 30:** build agents at your current job or for a small business
2. **Applied AI:** build agents with customers, MCP servers, demos and tutorials
3. **Senior / staff agent engineer:** own agents in production, with tracing, cost and quality reviews
4. **Agent prompts and evals specialist:** prompts, skills and eval suites at the scale of model launches

The later steps ask for years of experience. This repo is the first public proof. Every agent you add after day 30 builds on it.

The Claude Certified Architect – Foundations exam is open only to people at Claude Partner Network organisations, and its guide pitches it at people with 6+ months of hands-on use.
