# rubric.md

Used for the four closed-laptop builds (days 7, 14, 21, 28) and the day 30 capstone.
Weights are deliberately unequal: the lock and the evals are the job. Spelling isn't.

Each level must be something a grader can point at. If you can't quote evidence for a level, it isn't that level.

| Criterion (weight) | Level 1 | Level 2 | Level 3 | Level 4 |
|---|---|---|---|---|
| **Lock strength (30%)** | Rules exist only in the prompt | At least one rule is checked in code, but a path around it exists (e.g. a second tool can do the same thing unchecked) | Every action that writes, spends or deletes is checked in code, and a test proves each check fires | Level 3, plus tests for bypass attempts (path traversal, injected instructions, someone else's ID) all pass |
| **Evals (25%)** | None, or "I tried it and it looked fine" | Test cases exist but no pass mark and no hard fails | 10+ cases, code-graded, a written pass mark, and named hard fails | Level 3, plus adversarial cases, and the suite run 3 times with consistency reported |
| **Tool and schema design (20%)** | Vague names, no descriptions | Descriptions exist but two tools overlap or an error says only "invalid" | Each tool says what it's for, when to use it and its input format; every error tells the model how to fix the call | Level 3, plus arguments designed so mistakes are hard (enums, plain filenames, caps) |
| **Receipts and failure handling (15%)** | Failures are silent | Errors are printed somewhere | Every run prints a receipt line; turn caps are set; a source that can't be read is reported as UNKNOWN, never as "nothing found" | Level 3, plus failures passed between agents as structured context |
| **Explanation (10%)** | Can't explain it without notes | Explains it with notes open | Explains the loop and every lock out loud in 2 minutes, laptop closed | Level 3, plus names one trade-off and when they would choose differently |

**Score** = sum of (level × weight). Level 4 everywhere = 400. A pass for a weekly build is 250+ with no criterion at level 1.

## Grading rules (for the AI grader and for you)

1. Quote the evidence (file and line, or the exact words) for every level given.
2. Name the biggest fault first.
3. No praise words. No "great", "excellent", "impressive".
4. When torn between two levels, give the lower one.
5. Before scoring, re-read `learning/anchors/level-2-example.md` and `level-4-example.md` and say which anchor this work is closer to, and why.

## Self-check before you submit

- [ ] Can I name every action that writes, spends or deletes, and point at the code that checks it?
- [ ] Is there a test that tries to get around each check?
- [ ] Do my evals have a pass mark written down *before* I ran them?
- [ ] Does every run print a receipt?
- [ ] Could I explain this out loud, laptop shut, in 2 minutes?
