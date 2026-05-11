from datetime import UTC, datetime

from billing.invoice import InvoiceCreate, create_invoice
from billing.scheduler import collect_due_invoices


def test_collect_due_invoices_returns_empty_until_scheduling_exists():
    invoice = create_invoice(InvoiceCreate(customer_id="cus_123", amount_cents=1299))

    assert collect_due_invoices([invoice], datetime(2026, 5, 11, tzinfo=UTC)) == []
