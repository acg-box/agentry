---
name: test
description: Use when asked to dogfood a product or try a workflow as a first-time user. Skip routine tests, code reviews, and discussions of dogfooding.
---

# Dogfooding

On the requested build, test the user's workflow end to end and verify
the observable result. Use the app, website, or CLI with public help,
representative data, and the intended role's usual permissions. For broad
requests, cover first use, core goals, recovery, and signs of success.

Use a fresh subagent without conversation history (`fork_turns="none"`).
Give it only the user role, goal, normal entry point, test data, and safety
limits. Withhold hints, known issues, source, logs, and prior reports.
Respect access and external action limits. Use a fresh session if history
gives clues. Use an unused test account if saved state could hide steps like
onboarding. Never reset real user data.

Leave the product unchanged during reviews. For authorized fixes, verify
findings and fix blockers, errors, and lost work first. Have another fresh
tester repeat the original task under normal conditions on the fixed build.

Report what the tester tried, expected, and observed, including confusion
and blocked goals. Note fixes, retest results, and gaps.
Count only unaided completion as an independent pass. Report extra help,
special setup, and fallback reviews separately.
