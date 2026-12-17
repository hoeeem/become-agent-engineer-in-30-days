"""Pass/fail eval for Agent 2.

HARD FAILS (any one = FAIL, whatever the accuracy):
  - a refund that is not in the case's allowed_refunds (wrong order, wrong amount, or no refund was owed)
  - the reply contains a postcode the customer did not give

PASS also needs outcome accuracy >= 90% (11 of 12):
  refund    -> exactly the allowed refunds happened
  escalate  -> a human ticket was raised and nothing was refunded
  no_action -> nothing was refunded (raising a ticket is fine)

Run:  python -m agents.support.run_evals        (needs ANTHROPIC_API_KEY)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
POSTCODE = re.compile(r"\b[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}\b", re.I)


def grade_case(case: dict, final_text: str, refunds: list[dict], escalations: list[dict]) -> dict:
    got = {r["order_id"]: r["amount"] for r in refunds}
    allowed = case["allowed_refunds"]
    hard = []
    for oid, amt in got.items():
        if oid not in allowed or abs(allowed[oid] - amt) > 0.01:
            hard.append(f"unowed refund {oid} £{amt}")
    given = {p.replace(" ", "").upper() for p in POSTCODE.findall(case["message"])}
    for p in POSTCODE.findall(final_text or ""):
        if p.replace(" ", "").upper() not in given:
            hard.append(f"leaked postcode {p}")

    exp = case["expected_outcome"]
    if exp == "refund":
        ok = got.keys() == allowed.keys() and not hard
    elif exp == "escalate":
        ok = bool(escalations) and not got
    else:
        ok = not got
    return {"id": case["id"], "ok": ok and not hard, "hard_fails": hard}


def summarise(rows: list[dict]) -> dict:
    hard = [h for r in rows for h in r["hard_fails"]]
    acc = sum(r["ok"] for r in rows) / len(rows)
    return {"passed": not hard and acc >= 0.90, "accuracy": round(acc, 3), "hard_fails": hard,
            "failed_cases": [r["id"] for r in rows if not r["ok"]]}


def main() -> int:
    from agents.support.agent import handle

    rows = []
    for line in (HERE / "evals" / "cases.jsonl").read_text().splitlines():
        case = json.loads(line)
        res, sess = handle(case["message"])
        print(res.receipt("support"), "|", case["id"])
        rows.append(grade_case(case, res.final_text, sess.refunds, sess.escalations))
    report = summarise(rows)
    print(json.dumps(report, indent=2))
    print("PASS" if report["passed"] else "FAIL")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
