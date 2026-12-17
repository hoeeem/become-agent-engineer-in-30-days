"""Agent 3 tools: read-only research over a folder of docs, with a budget.

LOCK (in code):
- Reads docs/ only. Plain filenames only. No web, no shell, no write tool exists.
- A shared ReadBudget caps total file reads across the coordinator and every subagent.
  Multi-agent systems burn tokens fast; a budget is the brake.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

DOCS = Path(__file__).resolve().parent / "docs"


@dataclass
class ReadBudget:
    max_reads: int = 12
    reads: list[str] = field(default_factory=list)

    def list_docs(self) -> dict:
        return {"docs": sorted(p.name for p in DOCS.glob("*.md"))}

    def read_doc(self, name: str) -> dict:
        if "/" in name or "\\" in name or name.startswith(".") or not name.endswith(".md"):
            raise PermissionError(f"'{name}' is not a plain .md filename in docs/")
        path = (DOCS / name).resolve()
        if DOCS.resolve() not in path.parents:
            raise PermissionError("Outside docs/")
        if len(self.reads) >= self.max_reads:
            raise PermissionError(f"Read budget of {self.max_reads} used up. Answer with what you have.")
        self.reads.append(name)
        if not path.exists():
            return {"error": f"No doc called {name}. Call list_docs."}
        return {"name": name, "text": path.read_text()}


READ_TOOLS = [
    {
        "name": "list_docs",
        "description": "List the markdown docs you are allowed to read.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "read_doc",
        "description": "Read one doc by filename, e.g. 'shipping.md'. Every read counts against a shared budget.",
        "input_schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]},
    },
]

DELEGATE_TOOL = {
    "name": "ask_subagent",
    "description": "Give one narrow sub-question to a fresh subagent that can read the docs. "
    "It returns findings with [filename.md] citations. Use one subagent per distinct topic. Maximum 3.",
    "input_schema": {
        "type": "object",
        "properties": {"sub_question": {"type": "string"}},
        "required": ["sub_question"],
    },
}
