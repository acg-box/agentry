# Automation evidence and lifecycle

The supported tool and [Scheduled tasks documentation](https://learn.chatgpt.com/docs/automations)
define scheduler capabilities. Private storage is diagnostic only. Leave
undocumented behavior unknown. A workload or external service can provide
guarantees only within its proven scope.

## Evidence

A complete audit needs a documented inventory covering all relevant surfaces.
State sources, time, known task IDs, exclusions, and run-history limits. Keep
observed facts distinct from owner declarations, inferences with reasons and
confidence, and unknowns. Treat unmatched records as possible drift until
confirmed by a supported readback. Use permission names in place of secrets.

For a proposed change, distinguish authority over a task from authority over
its workload and access. Check that the tool can change the exact task and
preserve all other settings. Flag any work that still needs authorization.

## Activation and changes

Before activating a task with material effects or dependencies, check
[timing and capacity](contract-and-coordination.md#timing-and-capacity),
including the time zone, downtime, and catch-up behavior. Check affected
producers, consumers, shared writers, and current runs. Match a safe
preview or existing evidence to the prompt, model, tools, permissions, target,
and environment. A preview cannot prove execution. Confirm who receives
failure notifications and how to recover or retire the task.

Create staged tasks paused when supported. Otherwise disclose the risk of
immediate activation before creation. Missing evidence blocks only the
activation that depends on it. An authorized paused definition can still
proceed.

Consumers must support producer changes before the switch. When compatibility
is uncertain, pause affected tasks within authority. Before an incompatible
change, require run evidence that active work has finished. A pause alone
cannot prove this. If run state is unknown, keep the tasks paused.

Stage related definitions separately unless the tool updates them atomically.
Even then, activate one dependency, shared-writer, or incompatible protocol
change at a time. Verify the first run and its effects before proceeding.
If verification or compatibility fails, restore the prior definition when
authorized. Report affected IDs, verified state, and pending recovery work.

## Retirement

Pause first. Confirm from run records that no work remains active. Check that
no consumer needs the task. Resolve retention and preserve required outputs
and history. Keep the task paused while any of these checks remain open.
Delete only with explicit approval for that task. Verify deletion and report
pending cleanup. Avoid promises of recovery without evidence.
