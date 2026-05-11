from __future__ import annotations

import argparse
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DEFAULT_CONTEXT_ROOT = Path(__file__).resolve().parents[5] / "codex-context-store"

mcp = FastMCP("billing-context")
_context_root = DEFAULT_CONTEXT_ROOT


def _read_text(relative_path: str) -> str:
    path = (_context_root / relative_path).resolve()
    if not path.is_file() or _context_root.resolve() not in path.parents:
        raise FileNotFoundError(f"Context file not found: {relative_path}")
    return path.read_text(encoding="utf-8")


def _iter_context_files() -> list[Path]:
    return sorted(
        path
        for path in _context_root.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".json", ".txt"}
    )


@mcp.tool()
def get_ticket(ticket_id: str) -> str:
    """Return the full text for a ticket by ID, for example BILL-214."""
    return _read_text(f"tickets/{ticket_id}.md")


@mcp.tool()
def get_api_contract(name: str) -> str:
    """Return an external API contract by name, for example invoices."""
    return _read_text(f"api-contracts/{name}.md")


@mcp.tool()
def get_incident_report(slug: str) -> str:
    """Return an incident report by slug, for example 2026-04-29-early-collection."""
    return _read_text(f"incidents/{slug}.md")


@mcp.tool()
def search_product_docs(query: str) -> str:
    """Search product docs for a query and return matching snippets."""
    return _search(["product-docs"], query)


@mcp.tool()
def search_context(query: str) -> str:
    """Search every context source and return matching snippets."""
    return _search(["tickets", "product-docs", "api-contracts", "incidents"], query)


def _search(prefixes: list[str], query: str) -> str:
    terms = [term.lower() for term in query.split() if term.strip()]
    matches: list[str] = []
    for path in _iter_context_files():
        relative = path.relative_to(_context_root)
        if relative.parts[0] not in prefixes:
            continue
        text = path.read_text(encoding="utf-8")
        lower = text.lower()
        if not terms or all(term in lower for term in terms):
            snippet = text.strip().splitlines()[:8]
            matches.append(f"## {relative}\n" + "\n".join(snippet))
    return "\n\n".join(matches) if matches else "No matching context found."


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Codex Context Lab MCP server.")
    parser.add_argument(
        "--context-root",
        default=str(DEFAULT_CONTEXT_ROOT),
        help="Directory containing fake external context files.",
    )
    args = parser.parse_args()

    global _context_root
    _context_root = Path(args.context_root).expanduser().resolve()
    mcp.run()


if __name__ == "__main__":
    main()
