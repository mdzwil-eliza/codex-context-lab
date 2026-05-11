import pytest
from billing.invoice_state_machine import InvoiceStateMachine


def test_allows_draft_to_pending():
    assert InvoiceStateMachine.transition("draft", "pending") == "pending"


def test_allows_pending_to_paid():
    assert InvoiceStateMachine.transition("pending", "paid") == "paid"


def test_rejects_paid_to_pending():
    with pytest.raises(ValueError, match="Cannot transition"):
        InvoiceStateMachine.transition("paid", "pending")
