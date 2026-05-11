from collections.abc import Iterable
from datetime import datetime

from billing.invoice import Invoice


def collect_due_invoices(invoices: Iterable[Invoice], now: datetime) -> list[Invoice]:
    """Return invoices that are due for collection.

    The baseline service does not support scheduled invoices yet, so this currently returns an
    empty list. The demo task extends this behavior.
    """
    _ = (invoices, now)
    return []
