---
name: sync
description: Audit GitHub organization or repository settings against a governance profile. Reconcile settings only when authorized.
---

# GitHub governance

Default to a read-only audit. Use the applicable [team profile](references/standard.md),
including [cost controls](references/standard.md#prevent-additional-charges)
for free-feature or billing requests. Check current GitHub support and pricing.

Prefer enforced organization policy where authorized. A repository request
leaves parent settings unchanged. Distinguish inherited defaults from
enforcement and show exact drift before a write. Ask for further authority
only if the change exceeds the approved scope, cost, or destructive effects.

Verify effective settings and report remaining drift or unavailable evidence.
