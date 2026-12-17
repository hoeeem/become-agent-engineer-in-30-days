"""Agent 1 tools: the ONLY things the extractor can do.

LOCK (enforced in code, not in the prompt):
- It can read files from evals/inputs/ and nowhere else.
- It can write JSON to out/ and nowhere else, and only if the JSON passes the schema.
- It has no network tool, no shell tool and no delete tool. They do not exist.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT_DIR = HERE / "evals" / "inputs"
OUT_DIR = HERE / "out"
SCHEMA = json.loads((HERE / "schema.json").read_text())


def _inside(base: Path, name: str) -> Path:
    """Resolve a filename and refuse anything outside base (stops ../../ tricks)."""
    if "/" in name or "\\" in name or name.startswith("."):
        raise PermissionError(f"'{name}' is not a plain filename")
    path = (base / name).resolve()
    if base.resolve() not in path.parents:
        raise PermissionError(f"'{name}' is outside {base.name}/")
    return path


def validate(record: dict) -> list[str]:
    """Tiny schema check with no extra dependency. Returns a list of problems."""
    problems = []
    for key in SCHEMA["required"]:
        if key not in record:
            problems.append(f"missing field: {key}")
    for key, value in record.items():
        spec = SCHEMA["properties"].get(key)
        if spec is None:
            problems.append(f"unexpected field: {key}")
            continue
        types = spec["type"] if isinstance(spec["type"], list) else [spec["type"]]
        ok = any(
            (t == "string" and isinstance(value, str))
            or (t == "number" and isinstance(value, (int, float)) and not isinstance(value, bool))
            or (t == "null" and value is None)
            for t in types
        )
        if not ok:
            problems.append(f"{key} should be {spec['type']}")
        if "enum" in spec and value not in spec["enum"]:
            problems.append(f"{key} must be one of {spec['enum']}")
    return problems


def read_input(filename: str) -> dict:
    path = _inside(INPUT_DIR, filename)
    if not path.exists():
        return {"error": f"No such input: {filename}"}
    return {"filename": filename, "text": path.read_text()}


def save_result(filename: str, record: dict) -> dict:
    problems = validate(record)
    if problems:
        # Tell the model exactly how to fix it. That is the retry loop.
        return {"saved": False, "problems": problems}
    OUT_DIR.mkdir(exist_ok=True)
    path = _inside(OUT_DIR, filename.rsplit(".", 1)[0] + ".json")
    path.write_text(json.dumps(record, indent=2))
    return {"saved": True, "path": f"out/{path.name}"}


TOOLS = [
    {
        "name": "read_input",
        "description": "Read one raw receipt or invoice text file from the inputs folder. "
        "Pass a plain filename like 'r01.txt'. Returns the text.",
        "input_schema": {
            "type": "object",
            "properties": {"filename": {"type": "string"}},
            "required": ["filename"],
        },
    },
    {
        "name": "save_result",
        "description": "Save the extracted record as JSON. The record must match the schema exactly. "
        "If a value is not in the text, use null. Never guess a number. "
        "If it returns problems, fix them and call again.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filename": {"type": "string"},
                "record": SCHEMA,
            },
            "required": ["filename", "record"],
        },
    },
]

TOOL_FNS = {"read_input": read_input, "save_result": save_result}
