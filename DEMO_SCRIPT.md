# Demo Script

## Setup

Start from:

```bash
git checkout demo/01-naive
uv sync --group dev
```

## Part 1: Naive Prompt

Prompt:

```text
Add scheduled invoice support.
```

Observe what Codex asks, assumes, or misses. The point is not that Codex is bad. The point is that
the context contract is underspecified.

## Part 2: Repo Instructions

Switch to:

```bash
git checkout demo/02-context-managed
```

Prompt:

```text
Read the repo instructions and inspect the billing service before proposing a plan.
Do not edit code yet.
```

Then:

```text
Implement scheduled invoice support in the smallest safe way.
Follow the billing service rules.
Update tests and docs.
```

## Part 3: MCP

Switch to:

```bash
git checkout demo/03-mcp-enabled
```

Prompt:

```text
Use the ticket server to inspect BILL-214.
Then compare the ticket requirements against the current implementation plan.
Do not edit code until you identify any missing requirements.
```

Then:

```text
Now implement the smallest safe change that satisfies BILL-214.
Use the repo instructions, billing service rules, and ticket requirements.
Update tests and docs.
```

## Part 4: Context Management

Prompt:

```text
Before I compact, summarize the durable state:
- original ticket requirements
- files changed
- test status
- unresolved risks
- decisions made
```

Run:

```text
/compact
```

Prompt:

```text
What remains to be done before this is PR-ready?
```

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
