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
confirmed. Omit credentials and secret values.

## Activation and changes

For material effects, match available evidence to the prompt, model, tools,
permissions, target, and environment. A preview cannot prove execution.
Create staged tasks paused when supported. Otherwise disclose the risk of
immediate activation before creation. Block only activation that depends on
missing evidence.

Keep the prior definition for rollback. Consumers must support producer changes
before the switch. When compatibility is uncertain, pause affected tasks
within authority. A pause blocks new starts but cannot prove active work has
finished. Require run evidence before an incompatible change.

Stage changes to interdependent tasks or shared writers one at a time unless
the tool guarantees atomicity. Check initial outcomes and effects. Restore the
prior definition within authority if verification or compatibility fails.

## Retirement

Deletion requires explicit approval, a paused task, no active runs or remaining
consumers, and a clear retention decision for outputs and history. If activity
is unknown, leave the task paused. Report any pending work and avoid promises
of recovery without evidence.
