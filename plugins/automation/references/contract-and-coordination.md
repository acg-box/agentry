# Automation coordination

Separate dependency order from shared resources. A schedule alone proves
neither successful handoff nor exclusive access. Identify duplicate work by
target, effect, and idempotency domain. Only the workload or platform owner
can enforce these guarantees. Independent tasks need no added coordination.

## Dependencies

Combine work when timing, failure handling, and replay can share one owner.
Otherwise require committed outputs from every producer for the same business
cycle. A success receipt must identify the producer, cycle, versions, and commit
time. The consumer must reject missing, stale, incompatible, or ambiguous input.
Check paused or missing producers. Cycles need bounded feedback and a stop rule.

A receipt must refer to the committed output. Separate systems need a verified
commit protocol for atomicity. After partial failure, resume from a checkpoint
or replay completed effects idempotently.

## Shared writers

Serialize competing writes or require an idempotency key and a target-enforced
claim. A lease requires a monotonic fencing token so the target rejects stale
writers. A local lock covers only participants that share and honor it.
Dependencies between writers still require a valid handoff. If guarantees
are unavailable, combine the work, keep one trigger active, or use an
orchestrator that can enforce them.

## Timing and capacity

Compare cadence, runtime, and quotas. Spacing can reduce contention. Confirm
actual overlap from run times and harm from effects or exhausted capacity.
A scheduled start alone proves neither. For overlapping or missed runs, check
the applicable policy (skip, coalesce, queue, replace, or parallel), backlog
age, deadline, retry owner, and overrun response.

Consider business timezone, calendar exceptions, downtime, unattended access,
and notification coverage when they affect the result. Record outcomes,
partial effects, and recovery ownership for material runs.
