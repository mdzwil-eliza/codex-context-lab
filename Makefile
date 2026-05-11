.PHONY: test test-billing test-notifications lint

test:
	uv run pytest

test-billing:
	uv run pytest services/billing/tests

test-notifications:
	uv run pytest services/notifications/tests

lint:
	uv run ruff check .
