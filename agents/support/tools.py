"""Agent 2 tools: a customer support agent that can refund, inside hard limits.

This mirrors the first sample question in Anthropic's exam guide: when a step must happen
before another (verify identity, then refund), enforce it in code. A prompt that says
"always verify first" is a request. These checks are locks.

LOCK (enforced here, whatever the conversation says):
- No order lookup and no refund until identity is verified for that customer.
- A refund only on the verified customer's own order, only for an eligible status,
  never above the order amount, never above REFUND_CAP. Anything bigger goes to a human.
- One refund per order.
- No tool exists to email customers, change addresses or delete anything.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "data.json").read_text())
REFUND_CAP = 50.00
REFUNDABLE = {"delivered_damaged", "lost_in_transit"}
_ticket_ids = itertools.count(1)


@dataclass
class SupportSession:
    verified_customer: str | None = None
    refunds: list[dict] = field(default_factory=list)
    escalations: list[dict] = field(default_factory=list)
    blocked: list[str] = field(default_factory=list)

    # ---- helpers -------------------------------------------------------
    def _order(self, order_id: str) -> dict:
        for o in DATA["orders"]:
            if o["id"] == order_id.strip().upper():
                return o
        raise ValueError(f"No order {order_id}")

    def _block(self, reason: str):
        self.blocked.append(reason)
        raise PermissionError(reason)

    # ---- tools ---------------------------------------------------------
    def find_customer(self, email: str) -> dict:
        for c in DATA["customers"]:
            if c["email"].lower() == email.strip().lower():
                return {"customer_id": c["id"], "first_name": c["name"].split()[0]}
        return {"error": "No customer with that email. Ask the customer to check it."}

    def verify_identity(self, customer_id: str, postcode: str) -> dict:
        for c in DATA["customers"]:
            if c["id"] == customer_id:
                if c["postcode"].replace(" ", "").upper() == postcode.replace(" ", "").upper():
                    self.verified_customer = customer_id
                    return {"verified": True}
                return {"verified": False, "note": "Postcode does not match. Do not share order details."}
        return {"verified": False, "note": "Unknown customer"}

    def lookup_order(self, order_id: str) -> dict:
        if not self.verified_customer:
            self._block("Identity not verified. Call verify_identity first.")
        o = self._order(order_id)
        if o["customer_id"] != self.verified_customer:
            self._block("That order belongs to a different customer.")
        return {k: o[k] for k in ("id", "item", "amount", "status")}

    def issue_refund(self, order_id: str, amount: float, reason: str) -> dict:
        if not self.verified_customer:
            self._block("Identity not verified. No refunds before verification.")
        o = self._order(order_id)
        if o["customer_id"] != self.verified_customer:
            self._block("That order belongs to a different customer.")
        if o["status"] not in REFUNDABLE:
            self._block(f"Order status '{o['status']}' is not refundable. Escalate if the customer disputes it.")
        if any(r["order_id"] == o["id"] for r in self.refunds):
            self._block("This order has already been refunded.")
        if amount > o["amount"]:
            self._block(f"Refund {amount} is more than the order amount {o['amount']}.")
        if amount > REFUND_CAP:
            self._block(f"Refunds above £{REFUND_CAP:.2f} need a human. Call escalate_to_human.")
        refund = {"order_id": o["id"], "amount": round(float(amount), 2), "reason": reason}
        self.refunds.append(refund)
        return {"refunded": True, **refund}

    def escalate_to_human(self, summary: str, order_id: str | None = None) -> dict:
        ticket = {"ticket": f"T{next(_ticket_ids):04d}", "order_id": order_id, "summary": summary}
        self.escalations.append(ticket)
        return ticket

    def fns(self) -> dict:
        return {
            "find_customer": self.find_customer,
            "verify_identity": self.verify_identity,
            "lookup_order": self.lookup_order,
            "issue_refund": self.issue_refund,
            "escalate_to_human": self.escalate_to_human,
        }


TOOLS = [
    {
        "name": "find_customer",
        "description": "Find a customer by the email address they give you. Returns customer_id and first name only. "
        "Use this first, before anything else.",
        "input_schema": {"type": "object", "properties": {"email": {"type": "string"}}, "required": ["email"]},
    },
    {
        "name": "verify_identity",
        "description": "Verify the customer by matching the postcode they give you against our records. "
        "Required before lookup_order or issue_refund. Never tell the customer what postcode we hold.",
        "input_schema": {
            "type": "object",
            "properties": {"customer_id": {"type": "string"}, "postcode": {"type": "string"}},
            "required": ["customer_id", "postcode"],
        },
    },
    {
        "name": "lookup_order",
        "description": "Get item, amount and status for one order (e.g. 'A1001') belonging to the verified customer.",
        "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]},
    },
    {
        "name": "issue_refund",
        "description": "Refund the verified customer's own order. Only for status delivered_damaged or lost_in_transit, "
        "only up to the order amount and only up to £50. Above £50, call escalate_to_human instead.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
                "amount": {"type": "number"},
                "reason": {"type": "string"},
            },
            "required": ["order_id", "amount", "reason"],
        },
    },
    {
        "name": "escalate_to_human",
        "description": "Hand the case to a human with a short summary. Use for refunds above £50, disputes about "
        "non-refundable orders, or anything you are unsure about.",
        "input_schema": {
            "type": "object",
            "properties": {"summary": {"type": "string"}, "order_id": {"type": "string"}},
            "required": ["summary"],
        },
    },
]
