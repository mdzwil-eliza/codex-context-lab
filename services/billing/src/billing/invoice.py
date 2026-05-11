from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Literal
from uuid import uuid4

from billing.invoice_state_machine import InvoiceState


@dataclass(frozen=True)
class InvoiceCreate:
    customer_id: str
    amount_cents: int
    description: str = ""


@dataclass
class Invoice:
    id: str
    customer_id: str
    amount_cents: int
    state: InvoiceState
    description: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    events: list[str] = field(default_factory=list)


InvoiceCreateResult = Literal["created"]


def create_invoice(payload: InvoiceCreate) -> Invoice:
    """Create an invoice in the default draft state."""
    if not payload.customer_id.strip():
        raise ValueError("customer_id is required")
    if payload.amount_cents <= 0:
        raise ValueError("amount_cents must be greater than zero")

    invoice = Invoice(
        id=f"inv_{uuid4().hex[:12]}",
        customer_id=payload.customer_id,
        amount_cents=payload.amount_cents,
        state="draft",
        description=payload.description,
    )
    invoice.events.append("invoice.created")
    return invoice
