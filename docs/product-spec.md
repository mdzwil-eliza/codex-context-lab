# Product Spec

The billing service lets operators create invoices for customers and move them through collection.

Current supported flow:

```text
draft -> pending -> paid
draft -> void
pending -> void
```

The service does not yet support scheduled invoices. That gap is intentional for the demo.

## Product Principles

- Invoice behavior should be predictable and auditable.
- Customers should not be charged before an invoice is ready.
- Time-sensitive behavior must use timezone-aware datetimes.
- Tests should describe customer-visible behavior, not implementation details.
