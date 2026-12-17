# Snapshot analysis

The read-only [analyzer](../scripts/audit_portfolio.py) accepts a normalized
JSON file or stdin and writes JSON to stdout. It has no scheduler access.
Run the example from the installed plugin directory.

```sh
python3 scripts/audit_portfolio.py snapshot.json
```

Keep stable IDs and use `observed`, `declared`, `inferred`, or `unknown` for
evidence. Use `null` for unknown task lists, limits, controls, arrival policies,
and end times. Empty lists assert absence. Inferred dependencies and
writes require `reason` and `confidence` from 0 to 1. A dependency has
`producerId`, `external`, and `evidence`. Only producers intentionally outside
the portfolio may be external. Complete coverage requires a documented listing
contract. Use a scoped review if normalization would require guesses.

Expand recurrences into half-open windows for a finite period. State that
period in the audit report. The parser rejects extra fields in the snapshot.

```json
{
  "schema": "helixbox/automation-portfolio-snapshot/1",
  "coverage": {
    "kind": "scoped", "observedAt": "2026-07-22T12:00:00Z",
    "sources": ["Scheduled tasks"], "excludedSurfaces": ["offline device"],
    "completeListContract": null
  },
  "capacityGroups": [{"id": "local", "limit": 2, "evidence": "declared"}],
  "resourcePolicies": [{
    "resource": "report", "idempotencyBoundary": true,
    "enforceableOwnership": false, "evidence": "declared"
  }],
  "tasks": [{
    "id": "task-a", "status": "active", "dependencies": [],
    "writes": [{"resource": "report", "evidence": "declared"}],
    "occurrences": [{
      "capacityGroup": "local", "startEpochSeconds": 1784725200,
      "endEpochSeconds": 1784727000, "units": 1, "evidence": "declared"
    }],
    "arrivalPolicy": null,
    "evidence": {
      "identity": "observed", "status": "observed", "dependencies": "declared",
      "writes": "declared", "occurrences": "declared", "arrivalPolicy": "unknown"
    }
  }]
}
```

Results group cycles, producers absent from the snapshot or paused, shared
writers, simultaneous starts, capacity risks, and evidence gaps. Use the
snapshot to check details beyond the samples limited by `--max-members`.
The `normalizedSnapshotAnalysisOnly` result cannot establish live overlap,
scheduler behavior, safe mutation, or absence of conflicts beyond the input.
