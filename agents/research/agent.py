"""Agent 3: research agent that MAY delegate to subagents (week 3).

JOB: answer a question from docs/ only, with a [filename.md] citation on every claim, or say UNKNOWN.
LOCK: read-only docs/, a shared read budget, max 3 subagents, turn caps on everyone. No web.
RECEIPT: one line per run, including how many reads and subagents were used.

Design note (Dec 2026): Anthropic's "Unhobbling agent harnesses" measured that FORCING delegation to a
specialist raised cost ~55% with no gain, and that a single agent often beat a fixed team. So the lead
agent can read docs itself and only delegates when a question splits into separate topics.
The budgets stay as hard backstops, and the agent is told what they are.

This is exam scenario 3 (multi-agent research) in miniature: task decomposition (sample Q7) and
passing errors back as structured context (Q8).

Run:  python -m agents.research.agent "Do subscribers in Jersey get free shipping?"
"""

from __future__ import annotations

import sys

from agents.common.loop import run_agent
from agents.research.tools import DELEGATE_TOOL, READ_TOOLS, ReadBudget

MAX_SUBAGENTS = 3

SUB_SYSTEM = """You research one narrow sub-question using the docs only.
Call list_docs, read only what you need, then reply in 1-4 bullet points.
Every bullet ends with the doc it came from in square brackets, e.g. [shipping.md].
If the docs do not answer it, reply exactly: NOT IN DOCS. Never use outside knowledge."""

COORD_SYSTEM = """You answer a customer question using only the docs (list_docs, read_doc).
Your limits: 12 doc reads shared with any subagents, 3 subagents, 6 turns for you, 5 for each subagent.
Read the docs yourself for simple questions. Delegate with ask_subagent only when the question splits into
separate topics that each need their own reading. Make sure every topic in the question gets covered.
Rules:
- Every sentence with a fact ends with its [filename.md] citation, copied from the findings.
- If a subagent reports NOT IN DOCS or an error, say so. Never fill the gap from memory.
- If the docs cannot answer the question at all, reply with the single word UNKNOWN on the first line.
End with a line: SOURCES: the filenames you cited."""


def answer(question: str, client=None):
    budget = ReadBudget()
    subagent_runs = []

    def ask_subagent(sub_question: str) -> dict:
        if len(subagent_runs) >= MAX_SUBAGENTS:
            raise PermissionError(f"Subagent limit of {MAX_SUBAGENTS} reached. Answer with what you have.")
        res = run_agent(
            system=SUB_SYSTEM,
            user_message=sub_question,
            tools=READ_TOOLS,
            tool_fns={"list_docs": budget.list_docs, "read_doc": budget.read_doc},
            max_turns=5,
            client=client,
        )
        subagent_runs.append(res)
        if res.status != "DONE":
            # Structured error context for the coordinator, not a silent empty result.
            return {"error": "subagent stopped at its turn cap", "sub_question": sub_question,
                    "partial": res.final_text}
        return {"sub_question": sub_question, "findings": res.final_text}

    result = run_agent(
        system=COORD_SYSTEM,
        user_message=question,
        tools=READ_TOOLS + [DELEGATE_TOOL],
        tool_fns={"list_docs": budget.list_docs, "read_doc": budget.read_doc, "ask_subagent": ask_subagent},
        max_turns=6,
        client=client,
    )
    return result, budget, subagent_runs


if __name__ == "__main__":
    res, budget, subs = answer(" ".join(sys.argv[1:]))
    print(res.receipt("research"), f"| Reads {len(budget.reads)} | Subagents {len(subs)}")
    print(res.final_text)
