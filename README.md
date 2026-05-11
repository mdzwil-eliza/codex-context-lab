# Codex Context Lab

Codex Context Lab is a small billing-service repository for demonstrating context management in
Codex. The live demo asks Codex to add scheduled invoice support while progressively improving the
context contract.

The repository is intentionally small in code and larger in surrounding context. That makes it easy
to show why stable instructions, reusable workflows, external context, tests, and diff review all
matter.

## Quickstart

```bash
uv sync --group dev
uv run pytest
make test-billing
```

## Demo Branches

```text
demo/01-naive
demo/02-context-managed
demo/03-mcp-enabled
```

Each branch starts from the same billing feature gap: scheduled invoices are not implemented yet.
The difference is how much context Codex has available.
