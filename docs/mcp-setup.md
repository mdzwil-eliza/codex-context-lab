# MCP Setup

The demo uses a local MCP server to simulate external company systems. The app repo does not store
the authoritative ticket or external API contract. Those live in the sibling context store:

```text
/Users/mdzwil/code/lms-repos/codex-context-store
```

The MCP server lives in:

```text
/Users/mdzwil/code/lms-repos/codex-context-lab/mcp/fake-ticket-server
```

## Tools Exposed

- `get_ticket(ticket_id)`
- `get_api_contract(name)`
- `search_product_docs(query)`
- `search_context(query)`
- `get_incident_report(slug)`

## Codex Config Snippet

Add a server entry like this to your Codex MCP configuration:

```toml
[mcp_servers.billing-context]
command = "uv"
args = [
  "--directory",
  "/Users/mdzwil/code/lms-repos/codex-context-lab/mcp/fake-ticket-server",
  "run",
  "context-lab-mcp",
  "--context-root",
  "/Users/mdzwil/code/lms-repos/codex-context-store"
]
```

Do not copy the context store into the app repo. The point of the demo is that requirements and
external contracts are discovered through MCP.

## Demo Prompt

```text
Use the ticket server to inspect BILL-214. Then compare the ticket requirements against the current
implementation plan. Do not edit code until you identify any missing requirements.
```

## Fallback

If MCP is unavailable during the live demo, use:

```text
docs/fallback-ticket-BILL-214.md
```
