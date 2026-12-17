# Day 1 answer key (do not open until your answers are copied into learning/first-try.md)

Mark each item: **pass** only if the answer contains the key idea, not the right-sounding words.

## Part A

**A1.** Pass if two of: fully deterministic work (write plain code), one-pass classification or summarising (a single API call), prediction (an ML model), optimisation (a solver), or a job an existing Claude product already does. [S2 "Should this be an agent?"]

**A2.** Pass if all three: a `tool_result` block, inside a message with role `user`, carrying the same `tool_use_id` as the model's `tool_use` block. Half marks if the role is missing. [S9 Tool use with the Messages API]

**A3.** Tools, resources, prompts. All three for a pass. [S10]

**A4.** Pass if two of: transcripts (a searchable log), memory notes, wiki-style pages, injected context, offline review ("dreaming"). Reason: injected memory costs tokens in every session, and a wrong note gets carried into all of them. [S8]

**A5.** Pass if: a fixed, versioned set of test cases with the right answers, used to score the agent. Built from snapshots of real systems so it covers every case in a period in real proportions; hand-picked cases miss the boring and the weird ones. [S2 step 07]

## Part B

**B1. c.** When one step must happen before another, enforce it in code. Prompt instructions and examples (a, b) make it more likely, not certain. A bigger model (d) is the same gamble. [S1 task 1.4 and the theme of its first sample question]

**B2. b.** Tool descriptions are how the model chooses. Fix them first: what it's for, when to use it, example input, how it differs from its neighbour. Merging (a) or adding a router (c) is more work and may not be needed. [S1 task 2.1 and its second sample question]

**B3. c.** The coordinator can only make a good decision if it knows what failed and what was salvaged. Empty results (a) look like "nothing found", which is a silent lie. [S1 task 5.3]

**B4. b.** Project-level commands and skills live in the repo, so everyone who clones it gets them. `~/.claude` is personal. [S1 task 3.2]

**B5. b.** `-p` runs Claude Code non-interactively, so it doesn't wait for input. [S1 task 3.6]

**B6. c.** Batches suit large jobs that can wait (cheaper, results within the batch window). A merge-blocking check needs an answer now. [S1 task 4.5]

## Part C: pass criteria (code can check 1-4)

1. Valid JSON with `name`, `description` and `input_schema` (type object, properties city and date, both required).
2. The description says what the tool is for and the date format (e.g. YYYY-MM-DD).
3. The function rejects a date more than 7 days ahead without crashing the loop (returns an error dict or raises a clear error).
4. The error message names the fix ("use a date between today and YYYY-MM-DD"), not just "invalid".
5. (Tutor judges) Plain filenames, enums or formats used to make bad calls hard. [S1 task 2.1]

Pass = 1-4 all met. One hint allowed: "What would the model need to read in your error to fix its next call?"

## Scoring the whole diagnostic

12 items (5 + 6 + 1). Record, per item: answer, confidence, bucket.
Most people starting from zero will land at 3-6 "alone". That is the point. Day 30 uses the same format with new items.
