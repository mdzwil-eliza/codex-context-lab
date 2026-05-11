import pytest
from billing.invoice import InvoiceCreate, create_invoice


def test_create_invoice_starts_in_draft():
    invoice = create_invoice(
        InvoiceCreate(customer_id="cus_123", amount_cents=1299, description="Monthly plan")
    )

    assert invoice.customer_id == "cus_123"
    assert invoice.amount_cents == 1299
    assert invoice.state == "draft"
    assert invoice.events == ["invoice.created"]


def test_create_invoice_rejects_missing_customer_id():
    with pytest.raises(ValueError, match="customer_id is required"):
        create_invoice(InvoiceCreate(customer_id=" ", amount_cents=1299))


def test_create_invoice_rejects_non_positive_amount():
    with pytest.raises(ValueError, match="amount_cents"):
        create_invoice(InvoiceCreate(customer_id="cus_123", amount_cents=0))
