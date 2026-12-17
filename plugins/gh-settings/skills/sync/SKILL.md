---
name: sync
description: Audit GitHub organization or repository settings against a governance profile. Reconcile settings only when authorized.
---

# GitHub Settings

Default to a read-only audit. Apply the [governance standard](references/standard.md)
for scope, authority, and requested controls. Use the full standard for
comprehensive audits. Free-feature and cost requests also require
[cost controls](references/standard.md#prevent-additional-charges).
Check current GitHub documentation for API support, availability, and billing.

For organization-wide work, apply supported parent policies and defaults
first. Repository requests leave parent settings unchanged. Distinguish
inherited defaults from enforcement and show exact drift before a write.
Ask for further authority only if changes exceed the approved scope,
cost, or destructive effects.

Verify effective settings and report remaining drift or unavailable evidence.
