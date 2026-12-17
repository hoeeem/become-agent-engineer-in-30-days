"""A plain agent loop: the model calls tools in a loop until it stops or hits a cap.

No framework on purpose. Week 1 is about seeing every moving part.

Every run ends with a receipt line, so silence is never mistaken for success:
    Ran 2026-12-18T08:02 | Agent extractor | Turns 3 | Tool calls 4 | Status DONE
"""

from __future__ import annotations

import datetime as _dt
import json
import os
from dataclasses import dataclass, field
from typing import Any, Callable

DEFAULT_MODEL = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")

ToolFn = Callable[..., Any]


@dataclass
class RunResult:
    final_text: str
    turns: int
    tool_calls: list[dict] = field(default_factory=list)
    status: str = "DONE"  # DONE | STOPPED_AT_CAP | UNKNOWN

    def receipt(self, agent_name: str) -> str:
        now = _dt.datetime.now().strftime("%Y-%m-%dT%H:%M")
        return (
            f"Ran {now} | Agent {agent_name} | Turns {self.turns} | "
            f"Tool calls {len(self.tool_calls)} | Status {self.status}"
        )


def run_agent(
    *,
    system: str,
    user_message: str,
    tools: list[dict],
    tool_fns: dict[str, ToolFn],
    max_turns: int = 10,
    model: str | None = None,
    client: Any = None,
) -> RunResult:
    """Run the tool-use loop.

    tools     -> JSON tool definitions sent to the model
    tool_fns  -> the Python functions that actually run (the only things the agent can do)
    max_turns -> hard stop. An agent with no cap is how people burn money in an afternoon.
    """
    if client is None:
        import anthropic  # imported here so the lock tests run without an API key

        client = anthropic.Anthropic()

    messages: list[dict] = [{"role": "user", "content": user_message}]
    calls: list[dict] = []

    for turn in range(1, max_turns + 1):
        response = client.messages.create(
            model=model or DEFAULT_MODEL,
            max_tokens=2048,
            system=system,
            tools=tools,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            text = "".join(b.text for b in response.content if getattr(b, "type", "") == "text")
            return RunResult(final_text=text, turns=turn, tool_calls=calls)

        results = []
        for block in response.content:
            if getattr(block, "type", "") != "tool_use":
                continue
            fn = tool_fns.get(block.name)
            if fn is None:
                # The model asked for a tool that does not exist. Tell it, do not crash.
                output, is_error = {"error": f"Unknown tool {block.name}"}, True
            else:
                try:
                    output, is_error = fn(**block.input), False
                except PermissionError as exc:  # a lock fired
                    output, is_error = {"error": f"BLOCKED: {exc}"}, True
                except Exception as exc:  # report, never hide
                    output, is_error = {"error": f"{type(exc).__name__}: {exc}"}, True
            calls.append({"tool": block.name, "input": block.input, "is_error": is_error})
            results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(output, default=str),
                    "is_error": is_error,
                }
            )
        messages.append({"role": "user", "content": results})

    return RunResult(final_text="", turns=max_turns, tool_calls=calls, status="STOPPED_AT_CAP")
