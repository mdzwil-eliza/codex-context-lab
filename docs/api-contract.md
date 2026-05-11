# API Contract

This repository does not expose a live HTTP API. This document describes the serialized contract
for invoice operations as if they were served by a billing API.

## Create Invoice

Request:

```json
{
  "customer_id": "cus_123",
  "amount_cents": 1299,
  "description": "Monthly plan"
}
```

Response:

```json
{
  "id": "inv_abc123",
  "customer_id": "cus_123",
  "amount_cents": 1299,
  "description": "Monthly plan",
  "state": "draft",
  "created_at": "2026-05-11T14:00:00+00:00",
  "events": ["invoice.created"]
}
```

## Compatibility Rules

- Money values are integer cents.
- Datetimes must be timezone-aware ISO 8601 strings.
- New response fields must be documented here.
- Existing immediate invoice creation behavior must remain compatible.
