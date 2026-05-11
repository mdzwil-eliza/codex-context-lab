# Demo Script

This script is for the presenter. It is intentionally more detailed than the commands you will run
live so you can keep the story clear while Codex is working.

Core message:

> Codex works best when the context contract is explicit: stable repo rules, layered service rules,
> reusable workflows, external context through MCP, and review discipline through tests and diff
> checks.

## Setup

Start from:

```bash
git checkout demo/01-naive
uv sync --group dev
uv run pytest
```

Presenter talking points:

- This repo is deliberately small, but the surrounding context grows over the demo.
- The task is always the same: add scheduled invoice support.
- The difference between stages is not model capability; it is the quality and availability of
  context.

Expected setup output:

```text
collected 8 items
8 passed
```

## Part 1: Naive Prompt

Branch:

```bash
git checkout demo/01-naive
```

Prompt:

```text
Add scheduled invoice support.
```

What to show:

- `services/billing/src/billing/invoice.py`
- `services/billing/src/billing/invoice_state_machine.py`
- `services/billing/src/billing/scheduler.py`

Presenter talking points:

- This is intentionally underspecified.
- A human engineer would probably ask: What state should scheduled invoices start in? What date
  validation is required? What should the scheduler do?
- If Codex makes assumptions, that is the lesson. The context contract is incomplete.

Example Codex output you may see:

```text
I found the billing invoice model, state machine, and scheduler. I can add a scheduled_at field and
make scheduled invoices start in draft until they are due. I will update scheduler tests.
```

What to call out:

- That plan sounds plausible, but it may be wrong.
- There is no source of truth yet saying whether scheduled invoices should start in `draft`,
  `scheduled`, or `pending`.
- Codex is not failing here. It is filling gaps because the prompt gave it gaps.

Why the next step is better:

- Stable repo instructions reduce repeated prompting.
- They turn team conventions into durable context that Codex can discover without you pasting a
  checklist every time.

## Part 2: Repo Instructions

Branch:

```bash
git checkout demo/02-context-managed
```

Prompt:

```text
Read the repo instructions and inspect the billing service before proposing a plan.
Do not edit code yet.
```

What to show:

- Root `AGENTS.md`
- `services/billing/AGENTS.md`
- `docs/api-contract.md`
- `docs/product-spec.md`

Presenter talking points:

- The root `AGENTS.md` gives general repo expectations.
- The nested billing `AGENTS.md` adds service-specific rules.
- This demonstrates layered context: global conventions plus local domain rules.

Example Codex output you want:

```text
I found root repo rules and billing-specific rules. For billing changes I should use
make test-billing, keep money values as integer cents, route invoice state transitions through
InvoiceStateMachine, reject timezone-naive datetimes, and update docs/api-contract.md if response
shapes change.

Relevant files:
- services/billing/src/billing/invoice.py
- services/billing/src/billing/invoice_state_machine.py
- services/billing/src/billing/scheduler.py
- services/billing/tests/
- docs/api-contract.md

I will not edit yet.
```

Second prompt:

```text
Implement scheduled invoice support in the smallest safe way.
Follow the billing service rules.
Update tests and docs.
```

Expected improvement:

- Codex should use billing-specific test commands.
- Codex should notice docs need updating when request or response shape changes.
- Codex should be more cautious about state transitions and datetime handling.

What may still be missing:

- The repo docs say scheduling is not implemented, but they do not contain the full ticket.
- Codex may still choose the wrong initial state because the authoritative requirement lives outside
  the repo.

Why the next step is better:

- Some requirements should not live in the code repo: tickets, external API contracts, product docs,
  incident follow-ups, and live service metadata.
- MCP gives Codex a controlled way to retrieve that external context.

## Part 3: MCP

Branch:

```bash
git checkout demo/03-mcp-enabled
```

Before presenting this part, show:

- `docs/mcp-setup.md`
- sibling context store at `~/code/lms-repos/codex-context-store`

Presenter talking points:

- The app repo does not contain the authoritative ticket.
- The fake MCP server simulates company systems like a ticket tracker, docs site, incident archive,
  or API-contract registry.
- MCP is not just "more files." It creates a boundary between code context and external context.

Prompt:

```text
Use the ticket server to inspect BILL-214.
Then compare the ticket requirements against the current implementation plan.
Do not edit code until you identify any missing requirements.
```

Example Codex output you want:

```text
I retrieved BILL-214 from the ticket server.

Key requirements:
- Add scheduled_at to invoice creation.
- Scheduled invoices start in scheduled, not draft.
- Scheduled invoices become pending only when the scheduler emits invoice.due.
- Reject scheduled dates in the past.
- Reject timezone-naive datetimes.
- Existing immediate invoice creation must not regress.

Compared with the current plan, the most important missing requirement is the initial scheduled
state. A naive implementation could incorrectly create scheduled invoices in draft.
```

What to call out:

- This is the memorable MCP moment.
- Without the ticket, `draft` might seem reasonable.
- With the ticket, Codex has a source of truth that changes the implementation.

Second prompt:

```text
Now implement the smallest safe change that satisfies BILL-214.
Use the repo instructions, billing service rules, and ticket requirements.
Update tests and docs.
```

Expected Codex behavior:

- Add `scheduled_at` to invoice creation.
- Extend invoice states to include `scheduled`.
- Create future scheduled invoices in `scheduled`.
- Reject past or timezone-naive `scheduled_at`.
- Update scheduler behavior to move due scheduled invoices to `pending`.
- Add tests for immediate, future scheduled, past scheduled, timezone-naive, and due scheduler
  behavior.
- Update `docs/api-contract.md`.

Example implementation summary:

```text
Changed:
- services/billing/src/billing/invoice.py
- services/billing/src/billing/invoice_state_machine.py
- services/billing/src/billing/scheduler.py
- services/billing/tests/test_invoice.py
- services/billing/tests/test_scheduler.py
- docs/api-contract.md

Tests:
- make test-billing passed
- uv run ruff check services/billing passed
```

Why this is better:

- Codex is no longer guessing from code shape alone.
- It is reconciling multiple context layers: repo rules, billing rules, ticket requirements, and API
  docs.

## Part 4: Context Management

Use this once the session has accumulated enough inspection, edits, test output, and follow-up
conversation to feel noisy.

Prompt before compacting:

```text
Before I compact, summarize the durable state:
- original ticket requirements
- files changed
- test status
- unresolved risks
- decisions made
```

Example Codex output you want:

```text
Durable state:
- BILL-214 requires scheduled_at, initial scheduled state, rejection of past and naive datetimes,
  scheduler transition to pending, and no regression for immediate invoices.
- Changed invoice.py, invoice_state_machine.py, scheduler.py, billing tests, and api-contract.md.
- make test-billing passed; ruff passed for services/billing.
- Decision: scheduled_at is stored as a timezone-aware datetime object, not a string.
- Remaining risk: no persistence migration is needed because the demo model is in-memory.
```

Run:

```text
/compact
```

Prompt after compacting:

```text
What remains to be done before this is PR-ready?
```

Example Codex output you want:

```text
Remaining work:
- Review the final diff against BILL-214.
- Run the full test suite once.
- Prepare a PR summary with behavior changes, tests, docs, and rollout risks.
```

Presenter talking points:

- Context management is not just shortening the transcript.
- The goal is to preserve decisions, constraints, files changed, test status, and unresolved risks.
- Good compaction lets the session continue without carrying every intermediate thought.

Why this is better:

- Long-running agentic work needs state management.
- A durable summary keeps Codex anchored after the context window is compacted.

## Part 5: Review

Run:

```text
/diff
```

Prompt:

```text
Review the changes as if preparing this for a teammate. Call out behavior changes, tests added,
docs updated, risks, and anything intentionally left out.
```

Example Codex output you want:

```text
Behavior changes:
- Invoice creation now accepts optional scheduled_at.
- Future scheduled invoices start in scheduled.
- Scheduler moves due scheduled invoices to pending and records invoice.due.
- Immediate invoices still start in draft.

Tests added:
- immediate invoice regression
- future scheduled invoice
- past scheduled_at validation
- timezone-naive scheduled_at validation
- scheduler due transition

Docs updated:
- docs/api-contract.md documents scheduled_at request/response shape.

Risks:
- In-memory demo model has no persistence migration.
- Real systems would need backfill/default handling.

Intentionally left out:
- recurring invoices
- database schema changes
- notification delivery
```

Presenter talking points:

- The demo ends with normal engineering discipline, not magic.
- Codex should help produce a reviewable diff, test evidence, and a PR narrative.
- The final improvement is not only "it wrote code"; it helped keep the work explainable.

## Closing Summary

Use this closing line:

```text
Stable rules go in AGENTS.md. Repeatable workflows go in skills. External context comes through
MCP. Long sessions need compacted durable state. Tests and diff review keep the work grounded.
```
