# Architecture

Codex Context Lab is a deliberately small monorepo with two services.

## Billing Service

The billing service owns invoice creation, invoice state transitions, and scheduled collection
behavior. It is intentionally implemented as a small domain module rather than a web service so the
demo can focus on code changes and context retrieval.

Key files:

- `services/billing/src/billing/invoice.py`
- `services/billing/src/billing/invoice_state_machine.py`
- `services/billing/src/billing/scheduler.py`

## Notifications Service

The notifications service is a small neighboring service. It exists to make the repo feel like a
monorepo and to demonstrate that nested instructions can differ by service.

## Design Principle

Invoice lifecycle behavior should go through the state machine. Scheduler behavior should emit or
record domain events rather than silently mutating invoices.
