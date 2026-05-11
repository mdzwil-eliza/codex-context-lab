# Repository Expectations

This repository is a demo surface for Codex context management. Keep changes focused,
reviewable, and easy to explain live.

## Commands

- Install or refresh dependencies: `uv sync --group dev`
- Run all tests: `uv run pytest`
- Run lint: `uv run ruff check .`
- Run billing tests: `make test-billing`
- Run notifications tests: `make test-notifications`

## Engineering Rules

- Do not add production dependencies without asking.
- Public functions need docstrings.
- Prefer small pure functions over broad service-level conditionals.
- Keep domain rules in service code, not only in tests.
- Add or update tests when behavior changes.
- Update docs when public request or response shapes change.

## Demo Rules

- The scheduled invoice feature is intentionally absent from the starting branches.
- Do not implement scheduled invoice support unless the user asks for the live demo task.
- When implementing a ticket, cite the instruction source you used: repo instructions, nested
  service instructions, docs, MCP context, or fallback ticket.
