---
type: Workflow
title: Dogfooding
description: How Dogfooding tests a user goal independently and verifies a fix without coaching the tester.
tags: [dogfood, usability, subagents]
verified:
  - by: openwiki/0.11.0
    at: 2027-01-01T06:26:46.423Z
sources:
  - id: openwiki-source-3b475001cd509dba0b4b55b1
    resource: repo://plugins/dogfood/skills/test/SKILL.md
generated: { by: "codex", at: "2027-01-01T06:26:46.423Z" }
---

# Dogfooding

Use [`$dogfood:test`](../../plugins/dogfood/skills/test/SKILL.md) to find where
a new user gets stuck. For example, give the tester a sample account and
ask it to export an invoice. The tester must complete the workflow and
check the exported invoice. Naming the menu or button would hide problems
with discovery. Broad reviews include first use. If saved state can hide
onboarding, use an unused test account and preserve real user data.

The tester starts without conversation history and uses the product and
public help with representative data and the intended role's normal
permissions. The parent agent withholds implementation details and previous
findings. Only unaided completion counts as an independent pass. Report
extra help, special setup, and fallback reviews separately.

A review ends with observations. If the user requests fixes, the parent
agent verifies the problems. A fresh tester repeats the original task on
the corrected build under normal conditions. Report fixes, retest results,
and remaining gaps.

See [installation](../operations/validation.md) and the [repository map](../quickstart.md).
