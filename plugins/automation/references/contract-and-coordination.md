# Automation coordination

Separate dependency order from shared resources. A schedule alone proves
neither successful handoff nor exclusive access. Identify duplicate work by
target, effect, and idempotency domain. Only the workload or platform owner
can enforce these guarantees. Independent tasks with separate resources need
no added coordination.

## Dependencies

Combine work when timing, failure handling, and replay can share one owner.
Otherwise require committed outputs from every producer for the same business
cycle. A success receipt must identify the producer, cycle, input and output
versions, and commit time. The consumer must reject missing, stale,
incompatible, or ambiguous input.
Check paused or missing producers. Feedback loops need a new cycle key for
each iteration, a limit, and a stop rule.

Publish a receipt only after its output commits or in the same transaction.
Across systems, treat the result as ambiguous without a verified commit
protocol. After partial failure, resume from a durable checkpoint or replay
completed effects idempotently, even in a single combined task.

## Shared writers

Serialize competing writes or require a target-enforced claim with a stable
idempotency key per logical effect. Reuse the key on retry, even after a
lease changes. The target must reject conflicting values for one key. With
leases, check a monotonic fencing token on every write to reject stale
writers. A local lock covers only participants that share and honor it.
Dependencies between writers still require a valid handoff. If guarantees
are unavailable, combine the work, keep one trigger active, or use an
orchestrator that can enforce them.

## Timing and capacity

Compare cadence with high-percentile runtime, available capacity, and quotas.
Spacing can reduce contention. Confirm overlap from run times and harm from
effects or exhausted capacity.
A scheduled start alone proves neither. For overlapping or missed runs, check
the applicable policy (skip, coalesce, queue, replace, or parallel), maximum
backlog age, deadline, retry owner and cycle, and overrun response.

Check the business timezone, daylight-saving gaps and repeats, calendar
exceptions, downtime, catch-up, and unattended access when relevant. For
material runs, record the task and cycle, actual start and finish, outcome,
side effects, and recovery owner. A scheduled start alone cannot prove a write.
