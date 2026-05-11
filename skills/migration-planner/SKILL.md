# Migration Planner

Use this skill when a feature changes persisted data, API contracts, or state machines.

## Workflow

1. Identify all changed domain concepts.
2. Inspect affected tests before editing code.
3. Find API contract documentation.
4. Make the smallest safe implementation change.
5. Add or update tests for:
   - success path
   - invalid input
   - state transition behavior
6. Update documentation.
7. Produce a rollout note with risks and verification steps.

## Output

End with:

- files changed
- tests run
- migration or rollout risks
- documentation updated
