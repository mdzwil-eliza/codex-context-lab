from notifications.messages import build_invoice_ready_message


def test_build_invoice_ready_message():
    message = build_invoice_ready_message("cus_123", "inv_abc")

    assert message.recipient_id == "cus_123"
    assert message.subject == "Invoice ready"
    assert "inv_abc" in message.body
