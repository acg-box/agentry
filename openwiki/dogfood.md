---
type: Workflow
title: First-use testing
description: How Dogfood tests a user goal independently and verifies a fix without coaching the tester.
tags: [dogfood, usability, subagents]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-17T05:14:41.098Z
sources:
  - id: openwiki-source-3b475001cd509dba0b4b55b1
    resource: repo://plugins/dogfood/skills/test/SKILL.md
generated: { by: "codex", at: "2026-12-17T05:14:41.098Z" }
---

# First-use testing

Use [`$dogfood:test`](../plugins/dogfood/skills/test/SKILL.md) to find where
a new user gets stuck. For example, give the tester a sample account and
ask it to export an invoice. Naming the menu or button would hide problems
with discovery.

The tester starts without conversation history and uses the product and
public help. The parent agent keeps implementation details and previous
findings separate. If independent testing is unavailable, the report
identifies the limits of the review.

A review ends with observations. If the user requests fixes, the parent
agent verifies the problems and sends a fresh tester through the same goal
on the corrected build. The report distinguishes retested behavior from
remaining gaps.

See [installation](operations.md) and the [repository map](quickstart.md).
