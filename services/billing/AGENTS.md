# Billing Service Rules

These rules apply when working under `services/billing`.

## Domain Rules

- Money values are always integer cents.
- Invoice state transitions must go through `InvoiceStateMachine`.
- Scheduled or time-sensitive behavior must use timezone-aware datetimes.
- Never parse timezone-naive datetime strings.
- Scheduler behavior should record explicit invoice events.
- Existing immediate invoice creation behavior must not regress.

## Commands

- Use `make test-billing` instead of the root test command for focused billing changes.
- Run `uv run ruff check services/billing` before calling billing work complete.

## Documentation

- Update `docs/api-contract.md` when request or response shapes change.
- Update tests for success path, invalid input, and state transition behavior.
