from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    recipient_id: str
    subject: str
    body: str


def build_invoice_ready_message(customer_id: str, invoice_id: str) -> Notification:
    """Build the notification sent when an invoice is ready for collection."""
    return Notification(
        recipient_id=customer_id,
        subject="Invoice ready",
        body=f"Invoice {invoice_id} is ready for payment.",
    )
