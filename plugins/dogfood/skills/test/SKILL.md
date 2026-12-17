---
name: test
description: Use when asked to dogfood a product or try a workflow as a first-time user. Skip routine tests, code reviews, and discussions of dogfooding.
---

# Dogfood a product

Identify the build and the user's goal. For a broad request, cover the main
workflows, including first use, recovery from common mistakes, and how users
can tell they succeeded. Use an independent test account or session when
prior activity could give away the answer. Never reset real user data.
Respect limits on access, changes, and external actions.

Start a new subagent without conversation history (`fork_turns="none"`).
Give it only a role, a goal, the normal entry point, test data, and safety
limits. Withhold expected steps, known issues, and implementation details.

Ask the tester to rely only on the app, website, or CLI and public help.
Keep source code, logs, and prior reports out of the test. Have the tester
report what it tried, expected, and observed, including where it hesitated
or got stuck. Do not coach it. If an independent test is unavailable,
explain the limitation and label any fallback review separately.

For a review-only request, report findings without edits. When fixes are in
scope, verify the findings yourself and fix confirmed problems across the
requested workflows. Prioritize blocked goals, errors, and lost work over
personal preferences. Give a fresh tester the original goal on the corrected
build without hints. Report changes, results, and any untested or unresolved
issues.
