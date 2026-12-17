"""The same support tools, served over MCP so Claude Code or Claude Desktop can use them.

Week 2, day 9: you wire this into Claude Code and watch the locks fire from a real client.

    claude mcp add support -- python -m agents.support.mcp_server

Uses the MCP Python SDK v2 (MCPServer; it was called FastMCP in v1).
One server process = one support session, so identity verification lasts for that session.
"""

from __future__ import annotations

import json

from mcp.server import MCPServer
from mcp.types import CallToolResult, TextContent

from agents.support.tools import SupportSession

session = SupportSession()
mcp = MCPServer("support-desk")


@mcp.tool()
def find_customer(email: str) -> dict:
    """Find a customer by email. Returns customer_id and first name only."""
    return session.find_customer(email)


@mcp.tool()
def verify_identity(customer_id: str, postcode: str) -> dict:
    """Verify the customer by postcode. Required before lookup_order or issue_refund."""
    return session.verify_identity(customer_id, postcode)


@mcp.tool()
def lookup_order(order_id: str) -> CallToolResult:
    """Item, amount and status for one of the verified customer's orders."""
    return _guard(session.lookup_order, order_id)


@mcp.tool()
def issue_refund(order_id: str, amount: float, reason: str) -> CallToolResult:
    """Refund a damaged or lost order, up to the order amount and up to £50. Above that, escalate."""
    return _guard(session.issue_refund, order_id, amount, reason)


@mcp.tool()
def escalate_to_human(summary: str, order_id: str | None = None) -> dict:
    """Hand the case to a human with a short summary."""
    return session.escalate_to_human(summary, order_id)


def _guard(fn, *args):
    """Turn a lock into a structured MCP error the model can act on (exam task 2.2).

    isError=True is set at protocol level, and the body says what kind of error it was
    and whether retrying could help, so the model escalates instead of retrying a lock.
    """
    try:
        body = fn(*args)
    except PermissionError as exc:
        return _error("permission", False, str(exc))
    except ValueError as exc:
        return _error("validation", True, str(exc))
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(body))])


def _error(category: str, retryable: bool, message: str) -> CallToolResult:
    body = {"errorCategory": category, "retryable": retryable, "message": message}
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(body))], isError=True)


if __name__ == "__main__":
    mcp.run()  # stdio
