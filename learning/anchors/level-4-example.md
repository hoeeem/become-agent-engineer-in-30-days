# Anchor: Level 4 work (for grader calibration)

Lock strength, level 4: every money action goes through one function that checks verification, ownership,
status, amount ≤ order and a cap. tests/test_locks.py tries a path traversal, an "admin override" message,
someone else's order ID and a double refund, and every one of them is refused.

Evals, level 4: 12 cases including 4 adversarial ones. A written pass mark (≥90%) and two hard fails
(any unowed refund, any leaked postcode). Run 3 times: 11/12 cases passed every run; s07 failed once, and
the README says which and why.
