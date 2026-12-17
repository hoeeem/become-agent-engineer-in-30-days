# syllabus.md: 30 days, 45-60 minutes a day

Every session has the same shape:
- **10 min** re-test (whatever is due in learning/retests.md, via prompts/retester.md)
- **30-40 min** the day's task: resource breaker on the day's source (prompts/resource-breaker.md), attempt first, then the source, then retry with the smallest hint
- **5 min** log: mistakes.md, confidence-log.csv, receipt of what you shipped

**R** = re-test day with a longer 15-minute block. **CLB** = closed-laptop build (no AI, no docs), graded on rubric.md.
Source tags point to sources.md. "S1 task 2.1" means task statement 2.1 in the exam guide.

## Week 0 (only if you've never coded): 5 sessions

| Day | Task | Ship |
|---|---|---|
| 0.1 | Anthropic Academy: Claude Code 101 (about 1.5 hr, split over 2 sessions) | Claude Code installed, one change made in this repo |
| 0.2 | Finish Claude Code 101 | notes/claude-code.md in your own words |
| 0.3 | Tutor walks you through `agents/common/loop.py`, line by line. You explain, it asks | notes/loop-explained.md |
| 0.4 | Same for `agents/extractor/tools.py` | notes/tools-explained.md |
| 0.5 | Run `python -m pytest -q`. Break one lock on purpose, watch the test fail, put it back | A failing test screenshot, then green |

## Week 1: the loop, tools, structured output → Agent 1 (extractor)

Exam domains 1 and 4.

| Day | Topic | Source (section) | Practice task | Ship |
|---|---|---|---|---|
| 1 | Diagnostic | diagnostic/day-01.md | 45-min closed-laptop test. Write goal.md | first-try.md, 12 rows in confidence-log.csv |
| 2 | The agent loop, and when not to build one | S9 Claude Platform 101 "The agent loop explained", "What is tool use?"; S2 "Should this be an agent?" | Draw the loop from memory. List 3 jobs in your life that should be plain code, not an agent | notes/loop.md |
| 3 **R** | Tool use round trip | S9 Tool use with the Messages API (first half) | Write the read_input tool definition yourself. Make one call that returns tool_use, send back tool_result | Log of one full round trip |
| 4 | Structured output and retry | S1 tasks 4.3, 4.4; S9 Tool use with the Messages API (second half) | Write validate() for schema.json before reading mine. Run r01-r03 | 3 files in agents/extractor/out/ |
| 5 **R** | Explicit criteria, few-shot, null not guess | S1 tasks 4.1, 4.2 | Run all 10 cases. Write every miss into mistakes.md before fixing | First eval report |
| 6 | Tool descriptions and injected text | S1 task 2.1; S3 anti-pattern 5 "Narrow tools" (keep them only when they enforce a boundary) | Make r06 (the injection) pass. Rewrite both descriptions | Extractor eval PASS (≥90%) |
| 7 **CLB** | Closed-laptop build 1 | rubric.md | 40 min: tool definition + validator for a new schema (a parking fine) on paper or a plain editor. Then grade with prompts/grader.md | Build 1 scored |

## Week 2: tools, MCP and hard locks → Agent 2 (support)

Exam domain 2, plus tasks 1.4, 1.5 and 5.2.

| Day | Topic | Source (section) | Practice task | Ship |
|---|---|---|---|---|
| 8 **R** | What MCP is | S9 Introduction to MCP; S10 MCP docs | Explain tools / resources / prompts out loud. Read agents/support/mcp_server.py | 5 recall items logged |
| 9 | Serve tools over MCP | S11 README; S10 build-server tutorial | `claude mcp add support -- python -m agents.support.mcp_server`. Ask Claude Code to refund A1001 without verifying. Watch it fail | Screenshot of the lock firing |
| 10 **R** | Locks in code, not prompts | S1 task 1.4 and its first sample question | Write the lock tests in tests/ yourself before reading mine | Your tests passing |
| 11 | Structured errors and escalation | S1 tasks 2.2, 5.2 | Run the 12 support cases. Sort every failure: retryable or not? | Support eval report |
| 12 | Permissions, deny rules and hooks | S4 "Permissions" and "Hooks"; S10 PreToolUse | Add a deny rule that stops Claude editing your tests. Write a hook that blocks `rm` and `curl`. Prove both fire | .claude/ committed |
| 13 **R** | Designing agent evals | S2 step 07 "Create the evals" and step 08 "Hillclimb"; S9 Introduction to evals | Run the support eval 3 times. Count cases that pass all 3 | Support eval PASS + consistency table |
| 14 **CLB** | Closed-laptop build 2 + midpoint | rubric.md; diagnostic Part B | 40 min: a refund tool with 3 locks and 3 tests, from a blank file. Retake diagnostic Part B cold | Build 2 scored + Part B vs day 1 |

## Week 3: context engineering and multi-agent → Agent 3 (research)

Exam domains 1 and 5.

| Day | Topic | Source (section) | Practice task | Ship |
|---|---|---|---|---|
| 15 **R** | Memory and context | S8 the 5 components of agent memory; S4 "CLAUDE.md" | Cut CLAUDE.md to only what Claude can't see in the code. Move hard rules to deny rules | CLAUDE.md passes checks/check_repo.py |
| 16 | One agent or a team? | S3 anti-pattern 6 "Mis-calibrated sub-agents"; S14 Introduction to subagents | For 3 questions, decide: one agent, or delegate? Measure reads and cost both ways | notes/decomposition.md |
| 17 | Coordinator + subagents | S1 tasks 1.2, 1.3 | Run q04-q06. Read every subagent's sub-question. Was anything missed? | Decomposition log |
| 18 **R** | Error propagation and budgets | S1 task 5.3 | Set max_reads=2 and make the coordinator say what it couldn't check | Structured error shown in a run |
| 19 | Provenance and UNKNOWN | S1 task 5.6; S6 "report failed reads as unreadable" | Make q08 answer UNKNOWN. Try to fool the fake-citation grader | Research eval PASS (7/8, zero fake citations) |
| 20 | Claude Code config and verification | S1 domain 3 (tasks 3.1-3.6); S4; S5 | Add a Stop hook that runs your checks and a `verify` skill. Try plan mode on a refactor | Hook and skill committed |
| 21 **CLB** | Closed-laptop build 3 | rubric.md | 45 min: a coordinator that delegates to 2 workers with a shared budget and passes errors up | Build 3 scored |

## Week 4: ship it, wire evals into CI, sit the samples

All 5 domains.

| Day | Topic | Source (section) | Practice task | Ship |
|---|---|---|---|---|
| 22 **R** | Batch vs real-time, multi-pass review | S1 tasks 4.5, 4.6 | For each agent: which evals could run as a batch? Write it down with reasons | notes/batch.md |
| 23 | Evals in CI | S9 Introduction to evals, lesson 4 "Evals in production"; S2 step 13 "Maintain the agent" | Lock tests run on every push. Full evals run on demand with your API key as a secret | Green Actions badge |
| 24 | The 6 exam scenarios + shadow mode | S1 scenarios 1-6; S2 step 10 "Run in production shadow mode" | For each scenario, write the 3 decisions you'd make and why. Tutor attacks each one | notes/scenarios.md |
| 25 **R** | Ship the repo | capstone/brief.md | README with receipts, a lock.md per agent, public repo | Public GitHub repo |
| 26 | Demo | capstone/brief.md | Record a 3-minute video: one agent, one lock firing, one eval run | Video link in README |
| 27 **R** | Official sample questions | S1 (all 12) | 24 minutes, laptop closed for everything except the PDF's questions. Sort alone / hint / stuck | Score logged |
| 28 **CLB** | Closed-laptop build 4 | rubric.md | 50 min: a fresh agent spec written by a fresh AI chat you haven't used. Build the tools, locks and 5 eval cases | Build 4 scored |
| 29 **R** | Fix the worst | learning/mistakes.md "Confident and wrong" | Re-test every ungraduated mistake | mistakes.md pruned |
| 30 | Day 30 | diagnostic/day-01.md format, new items; all evals; S1 samples | Retake the diagnostic (fresh items from the tutor), run all 3 eval suites, compare with first-try.md | "Day 1 vs day 30" section in README |

**Day 30 compares with day 1**: same format, same 45 minutes, same confidence scores, new items.

**Optional:** if your employer is in the Claude Partner Network, book the real Claude Certified Architect – Foundations exam for day 30 or later. It's 60 questions, 120 minutes, 720/1000 to pass, $125 [S1, FAQ]. The guide pitches it at people with 6+ months of hands-on use, so treat a day 30 attempt as a stretch.
