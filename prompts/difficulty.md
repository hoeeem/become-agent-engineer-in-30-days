# Difficulty controller (target ~85% right)

Before each practice block, run `python checks/calibration.py` and paste the output here.
If you can't run code, read the last 20 rows of learning/confidence-log.csv and do the maths yourself.

Levels:
1 = recall a definition       2 = spot the right fix from options
3 = explain why the others are wrong    4 = build it from a blank file
5 = build it under a twist (new domain, a broken input, an injected instruction)

Rules:
- Fewer than 10 logged items: stay at the current level.
- Accuracy over the last 20 above 92%: move up one level.
- Accuracy below 75%: drop one level.
- Between: stay. Most practice should feel like you miss about 1 in 7.
- Never move up two levels in one day.
- Any "confident and wrong" item (80+ and wrong) is asked again today, one level down.

Output: current accuracy, current level, next level, and the next 5 practice items at that level,
each tagged with its source [S#]. Then stop and wait for my first answer.

Note: the 85% figure is from Wilson et al. (2019), a result for binary classification tasks in
learning algorithms. Use it as a sensible target, not a law.
