"""Confidence calibration + the 85% difficulty controller, in code.

Reads learning/confidence-log.csv (date,item,level,confidence,correct) and prints:
  - accuracy over the last 20 items -> what level to work at next
  - "confident and wrong" items (confidence >= 80 and incorrect) -> these go to the top of mistakes.md
  - average confidence vs actual accuracy (are you over- or under-confident?)

The 85% target comes from Wilson et al. (2019), a result for binary classification tasks in
learning algorithms. Treat it as a sensible target, not a law of human learning.

Run:  python checks/calibration.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

LOG = Path(__file__).resolve().parents[1] / "learning" / "confidence-log.csv"
WINDOW, LOW, HIGH = 20, 0.75, 0.92


def decide(rows: list[dict]) -> dict:
    recent = rows[-WINDOW:]
    if not recent:
        return {"accuracy": None, "level_now": 1, "next_level": 1, "reason": "No items logged yet."}
    acc = sum(r["correct"] for r in recent) / len(recent)
    level = recent[-1]["level"]
    if len(recent) < 10:
        nxt, why = level, f"Only {len(recent)} items. Need 10 before changing level."
    elif acc > HIGH:
        nxt, why = min(level + 1, 5), f"{acc:.0%} is too easy (above {HIGH:.0%}). Level up."
    elif acc < LOW:
        nxt, why = max(level - 1, 1), f"{acc:.0%} is too hard (below {LOW:.0%}). Drop a level."
    else:
        nxt, why = level, f"{acc:.0%} is in the zone ({LOW:.0%}-{HIGH:.0%}). Stay."
    return {"accuracy": round(acc, 3), "level_now": level, "next_level": nxt, "reason": why}


def load() -> list[dict]:
    rows = []
    for r in csv.DictReader(LOG.open()):
        rows.append({"date": r["date"], "item": r["item"], "level": int(r["level"]),
                     "confidence": int(r["confidence"]), "correct": r["correct"].strip().lower() in ("1", "yes", "true")})
    return rows


def main() -> int:
    rows = load()
    d = decide(rows)
    print(f"Last {min(len(rows), WINDOW)} items: accuracy {d['accuracy']} | level {d['level_now']} -> {d['next_level']}")
    print(" ", d["reason"])
    bad = [r for r in rows if r["confidence"] >= 80 and not r["correct"]]
    if bad:
        print("Confident and wrong (fix these first):")
        for r in bad[-10:]:
            print(f"  {r['date']}  {r['item']}  (said {r['confidence']}%)")
    if rows:
        avg_conf = sum(r["confidence"] for r in rows) / len(rows) / 100
        acc_all = sum(r["correct"] for r in rows) / len(rows)
        gap = avg_conf - acc_all
        label = "over-confident" if gap > 0.10 else "under-confident" if gap < -0.10 else "well calibrated"
        print(f"Average confidence {avg_conf:.0%} vs accuracy {acc_all:.0%}: {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
