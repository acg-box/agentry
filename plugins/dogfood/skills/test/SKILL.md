---
name: test
description: Use when asked to dogfood a product or try a workflow as a first-time user. Skip routine tests, code reviews, and discussions of dogfooding.
---

# Dogfood a product

Test the requested build through the app, website, or CLI and public help.
For broad requests, cover core goals, recovery from mistakes, and how users
recognize success.

Use a fresh subagent without conversation history (`fork_turns="none"`).
Give it only the user role, goal, normal entry point, test data, and safety
limits. No hints, known issues, source, logs, or prior reports. Use a fresh
session if prior activity reveals the answer. Never reset real user data.

Report what the tester tried, expected, and observed, including confusion
or blocked goals. Disclose any limits on independent testing. For reviews,
leave the product unchanged. When authorized, fix confirmed problems and
give another fresh tester the original goal on the corrected build. Report
what changed, what passed, and any remaining gaps.
