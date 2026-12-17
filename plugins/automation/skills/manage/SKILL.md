---
name: manage
description: Design or change Codex Scheduled tasks and recurring automations when the request or inspected evidence identifies that scope. Changes need explicit authority. Use audit for read-only reviews.
---

# Manage automations

Only change the task and action the user authorized. Design and review grant
no write access. Running a workload, editing its repository, changing access,
or cleaning worktrees requires separate authority.

Use the supported tool's live capabilities and defaults. Match an existing
definition by stable ID and target to avoid duplicates. Read it before changes
and verify the result. Preserve unrelated settings. Send the full definition
only when required. Never edit private scheduler storage, substitute another
task type, or expose raw directives or RRULEs.

An independent reminder or simple update needs no portfolio review or trial.
A verified definition proves configuration only. Report the change and any
gaps in verification.

Use [lifecycle safeguards](../../references/authority-and-lifecycle.md) for
material side effects, incompatible changes, or retirement. Apply
[coordination guidance](../../references/contract-and-coordination.md) when
tasks depend on each other, share resources, overlap, or replay.
