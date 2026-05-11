# Fallback Ticket: BILL-214

Use this only if the MCP ticket server is unavailable during the live demo.

## Requirements

- Add `scheduled_at` to invoice creation.
- Scheduled invoices start in `scheduled`, not `draft`.
- Scheduled invoices become `pending` only after the scheduler emits `invoice.due`.
- API must reject scheduled dates in the past.
- No timezone-naive datetime parsing.
- Existing immediate invoice creation behavior must not regress.

## Acceptance Criteria

- Creating an invoice without `scheduled_at` behaves as before.
- Creating an invoice with a future `scheduled_at` returns state `scheduled`.
- Creating an invoice with a past `scheduled_at` returns a validation error.
- Scheduler moves due scheduled invoices to `pending`.
- Tests cover immediate, future scheduled, and past scheduled cases.
