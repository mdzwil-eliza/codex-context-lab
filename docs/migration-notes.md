# Migration Notes

The current billing model is in-memory and does not require a database migration.

If a future feature changes persisted invoice fields, the implementation plan should include:

- field name and type
- default for existing records
- validation rules
- rollout or backfill risks
- tests that protect old and new behavior
