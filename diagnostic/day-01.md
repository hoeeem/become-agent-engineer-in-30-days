# Day 1 diagnostic (45 minutes, laptop closed)

This is a small version of day 30. You are not meant to pass it. You are meant to find out where you are.

**Rules**
- Pen and paper, or a plain text editor with no AI, no search and no docs.
- Before you answer each item, write a confidence from 0 to 100.
- Commit to an answer before looking at anything. Then copy your answers, word for word, into `learning/first-try.md`.
- Only then open `diagnostic/answer-key.md` (or ask the tutor to mark it).

**Timing:** Part A 10 min · Part B 20 min · Part C 15 min.

The Part B questions are written for this repo in the style of the official exam guide's task statements. They are not official exam items. The 12 official sample questions are in the exam guide [S1]: you sit those on day 27.

---

## Part A: recall (5 items, 2 minutes each)

**A1.** Name two kinds of job where you should NOT build an agent, and what you'd use instead.

**A2.** Your API call comes back with `stop_reason` set to `tool_use`. What exactly does your code send back next, in which role, and what links the two together?

**A3.** Name the three kinds of thing an MCP server can expose to a client.

**A4.** Name two kinds of agent memory, and one reason to keep the memory loaded into every session small.

**A5.** What is a golden dataset, and why build it from snapshots of real production data rather than hand-picked examples?

## Part B: judgement (6 items, about 3 minutes each)

**B1.** Your support agent sometimes issues a refund before it has checked who the customer is. Which fix do you reach for first?
- a) Add "ALWAYS VERIFY IDENTITY FIRST" in capitals to the system prompt
- b) Add three few-shot examples showing verification before refunds
- c) Make the refund tool refuse to run unless identity has been verified in this session
- d) Switch to a larger model

**B2.** Your agent keeps calling `search_orders` when the customer is asking about their account. Both tools exist and both work. What do you change first?
- a) Merge the two tools into one
- b) Rewrite both tool descriptions: what each is for, when to use it, an example input
- c) Add a router model in front of the agent
- d) Lower the temperature

**B3.** In a coordinator + subagents system, one subagent hits its time limit halfway through. What should the coordinator receive?
- a) An empty result, so it carries on with the others
- b) The string "failed"
- c) A structured error: what was attempted, any partial results, and whether a retry could help
- d) Nothing. The coordinator should restart every subagent

**B4.** Your team wants a `/review` command that everyone gets automatically when they clone the repo. Where does it go?
- a) `~/.claude/commands/` on each person's laptop
- b) `.claude/commands/` (or a skill in `.claude/skills/`) committed in the repo
- c) A paragraph in README.md
- d) The system prompt of every session

**B5.** Claude Code works on your laptop but hangs forever in your CI pipeline. What is the most likely fix?
- a) Give it a bigger timeout
- b) Run it non-interactively with the `-p` (print) flag
- c) Add "do not ask questions" to CLAUDE.md
- d) Run it inside Docker

**B6.** You have two jobs: 400 invoice extractions that run overnight and are needed by 9am, and a check that must block a pull request within a minute. Which should use the Message Batches API?
- a) Both
- b) Neither
- c) The overnight extractions only
- d) The pull-request check only

## Part C: small build (1 task, 15 minutes)

Write, from memory:

1. The JSON tool definition (name, description, input_schema) for `get_forecast(city, date)`.
2. A Python function `get_forecast(city: str, date: str)` that refuses any date more than 7 days from today, with an error message that tells the model exactly how to fix its call.

You don't need a real weather API. Return a fake forecast dict if the date is allowed.

---

## Sort every item into one bucket (after marking)

| Bucket | Meaning | What happens next |
|---|---|---|
| **Alone** | Right first time, no hint | Re-test on day 8 (if confidence was under 70, also day 3) |
| **One hint** | Right after the smallest hint | Log the hint in mistakes.md. Re-test days 2, 4, 8, 15 |
| **Stuck** | Still wrong after one hint | Log where you first went wrong. It drives week 1 |

Then run `python checks/calibration.py` once you've added your rows to `learning/confidence-log.csv`.
