---
name: test
description: Use when asked to dogfood a product or try a workflow as a first-time user. Skip routine tests, code reviews, and discussions of dogfooding.
---

# Dogfooding

Test the requested build through the app, website, or CLI and public help.
For broad requests, cover first use, core goals, recovery from mistakes,
and how users recognize success.

Use a fresh subagent without conversation history (`fork_turns="none"`).
Give it only the user role, goal, normal entry point, test data, and safety
limits. Withhold hints, known issues, source, logs, and prior reports.
Respect limits on access and external actions. Use a fresh session if local
history could reveal the answer. Use an unused test account if saved account
state could hide steps such as onboarding. Never reset real user data.

Report what the tester tried, expected, and observed, including confusion
or blocked goals. Label any fallback review separately if independent testing
is unavailable. For reviews, leave the product unchanged. When fixes are in
scope, verify findings and fix confirmed problems. Prioritize blocked goals,
errors, and lost work. Give another fresh tester the original goal on the
corrected build. Report what changed, what passed, and any remaining gaps.
