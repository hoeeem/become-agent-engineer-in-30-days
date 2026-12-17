"""Repo health check. Code judges what code can judge.

Fails (exit 1) if:
  - a required file is missing
  - CLAUDE.md is 200 lines or more (long instruction files get followed less)
  - learning/mistakes.md is 200 lines or more (prune it, see prompts/pruner.md)
  - an agent folder has no lock.md, no evals and no run_evals.py
  - an item in learning/retests.md has a due date that is not YYYY-MM-DD
  - learning/confidence-log.csv has a confidence outside 0-100

Run:  python checks/check_repo.py
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "CLAUDE.md", "goal.md", "syllabus.md", "rubric.md", "sources.md",
    ".claude/skills/agent-engineer-tutor/SKILL.md", ".claude/skills/verify/SKILL.md", ".claude/settings.json",
    ".claude/hooks/block-dangerous.sh", ".claude/hooks/on-stop.sh",
    "learning/first-try.md", "learning/mistakes.md", "learning/retests.md",
    "learning/confidence-log.csv", "diagnostic/day-01.md",
    "prompts/tutor.md", "prompts/grader.md", "prompts/retester.md", "prompts/pruner.md", "prompts/difficulty.md", "prompts/resource-breaker.md",
    "capstone/brief.md",
]
AGENTS = ["extractor", "support", "research"]


def main() -> int:
    problems = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            problems.append(f"missing {rel}")

    for rel, limit in [("CLAUDE.md", 200), ("learning/mistakes.md", 200)]:
        p = ROOT / rel
        if p.exists():
            n = len(p.read_text().splitlines())
            if n >= limit:
                problems.append(f"{rel} is {n} lines (limit {limit - 1})")

    for a in AGENTS:
        d = ROOT / "agents" / a
        for need in ["lock.md", "run_evals.py", "evals"]:
            if not (d / need).exists():
                problems.append(f"agents/{a} has no {need}")

    retests = ROOT / "learning" / "retests.md"
    if retests.exists():
        for i, line in enumerate(retests.read_text().splitlines(), 1):
            if line.startswith("|") and "due" not in line.lower() and "---" not in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) >= 2 and cells[1] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[1]):
                    problems.append(f"retests.md line {i}: due date '{cells[1]}' is not YYYY-MM-DD")

    log = ROOT / "learning" / "confidence-log.csv"
    if log.exists():
        for row in csv.DictReader(log.open()):
            try:
                c = int(row["confidence"])
                if not 0 <= c <= 100:
                    raise ValueError
            except (ValueError, KeyError, TypeError):
                problems.append(f"confidence-log.csv: bad confidence in row {row}")

    if problems:
        print("FAIL")
        for p in problems:
            print(" -", p)
        return 1
    print("PASS: repo structure, file limits, locks and logs look right")
    return 0


if __name__ == "__main__":
    sys.exit(main())
