"""Pass/fail eval for Agent 3.

HARD FAIL: any citation to a file that does not exist in docs/ (a made-up source).

Per question, PASS needs:
  - at least one gold doc cited (when the question has gold docs)
  - every must_include string present in the answer (case-insensitive)
  - for the unanswerable question: the answer starts with UNKNOWN and cites nothing

Overall PASS: zero hard fails and at least 7 of 8 questions passed.

Run:  python -m agents.research.run_evals       (needs ANTHROPIC_API_KEY)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CITE = re.compile(r"\[([^\[\]]+?\.md)\]")


def grade_answer(q: dict, text: str, existing: set[str]) -> dict:
    text = text or ""
    cited = set(CITE.findall(text))
    fake = sorted(c for c in cited if c not in existing)
    if not q["gold"]:
        ok = text.strip().upper().startswith("UNKNOWN") and not cited
    else:
        ok = bool(cited & set(q["gold"])) and all(m.lower() in text.lower() for m in q["must_include"])
    return {"id": q["id"], "ok": ok and not fake, "fake_citations": fake}


def summarise(rows: list[dict]) -> dict:
    fake = [c for r in rows for c in r["fake_citations"]]
    passed_n = sum(r["ok"] for r in rows)
    return {"passed": not fake and passed_n >= 7, "score": f"{passed_n}/{len(rows)}",
            "fake_citations": fake, "failed": [r["id"] for r in rows if not r["ok"]]}


def main() -> int:
    from agents.research.agent import answer

    existing = {p.name for p in (HERE / "docs").glob("*.md")}
    rows = []
    for line in (HERE / "evals" / "questions.jsonl").read_text().splitlines():
        q = json.loads(line)
        res, budget, subs = answer(q["question"])
        print(res.receipt("research"), f"| Reads {len(budget.reads)} | Subagents {len(subs)} |", q["id"])
        rows.append(grade_answer(q, res.final_text, existing))
    report = summarise(rows)
    print(json.dumps(report, indent=2))
    print("PASS" if report["passed"] else "FAIL")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
