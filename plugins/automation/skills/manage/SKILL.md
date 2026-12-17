---
name: manage
description: Design or change Codex Scheduled tasks and recurring automations, including reminders, monitors, and thread follow-ups. Changes need explicit authority. Use audit for read-only reviews.
---

# Scheduling

Only perform the authorized action on the specified task. Design and review
grant no write access. Workload runs and changes to repositories, connectors,
credentials, claims, or worktrees need separate authority for the exact
action and target.

Use the supported tool's current capabilities and defaults. Before creation,
check for an existing task by name, purpose, and target. Before changes, read
and retain the definition by stable ID. Preserve unrelated settings.
Send the full definition only when required. Read back the result and compare
it with the requested state. Report unsupported operations. Never edit private
scheduler storage, substitute another task type, or expose raw directives or
RRULEs.

Independent reminders, read-only follow-ups, and updates that leave effects
and coordination unchanged need no portfolio review or trial. Report the
change and any gaps. A verified definition proves configuration only.

Use [lifecycle safeguards](../../references/authority-and-lifecycle.md) for
material effects, coordination changes, or retirement. Apply
[coordination guidance](../../references/contract-and-coordination.md) when
tasks depend on each other, share resources, overlap, or replay.
