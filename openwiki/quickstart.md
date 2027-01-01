---
type: Quickstart Guide
title: Repository Quickstart
description: Navigation for the ACG Box repository that publishes small Codex engineering-standard plugins and their validation rules.
tags: [openwiki, repository, plugins, acg-release, macos-release, dogfood, automation]
openwiki:
  roles: [repository, workflow]
  change_kinds: [public-api, validation, documentation]
  source_paths: [README.md, AGENTS.md, .agents/plugins/marketplace.json]
  symbols: [acg-release, macos, automation, audit, manage, dogfood, test, acg-box]
  test_paths: [Makefile.toml]
  invariants: [The plugin manifest, marketplace entry, and repository VERSION must describe the same installable release.]
  validation_commands: [cargo make check]
sources:
  - id: openwiki-source-8e7150eb410f39fb723ea62d
    resource: repo://.agents/plugins/marketplace.json
  - id: openwiki-source-8037e2358a2c4f9b2c722a11
    resource: repo://AGENTS.md
  - id: openwiki-source-d2e490658308bc4b4744931f
    resource: repo://plugins/acg-release/skills/macos/SKILL.md
  - id: openwiki-source-50ee29f550eb1fac8155dbd7
    resource: repo://plugins/automation/references/portfolio-analysis.md
  - id: openwiki-source-23775c3de52f3ab95a13cb8b
    resource: repo://README.md
generated: { by: "codex", at: "2027-01-01T06:26:46.423Z" }
verified:
  - by: openwiki/0.11.0
    at: 2027-01-01T06:26:46.423Z
---

# Repository Quickstart

Agentry publishes ACG Box practices on the `acg-box` marketplace. Read
[AGENTS.md](../AGENTS.md) for project guidance. Use the skill and its
references for decisions that affect an actual task.

## Task Routing

| Workflow | Invocation | Scope |
| --- | --- | --- |
| [Dogfooding](workflows/dogfood.md) | `$dogfood:test` | Independent first use, confirmed fixes, and fresh retests |
| [Schedule Audit](workflows/automation.md) | `$automation:audit` | Read-only task review and snapshot analysis |
| [Scheduling](workflows/automation.md) | `$automation:manage` | Task design and authorized changes |
| [macOS Releases](workflows/acg-release.md) | `$acg-release:macos` | Sparkle ZIPs, installer PKGs, and notarization recovery |

## Development

Installable files live under `plugins/`. Automation includes a read-only
Python analyzer. Its tests and synthetic benchmarks live under
`dev/plugins/automation/`. See [installation and validation](operations/validation.md)
for local checks, package verification, and release limits.

## Keep the guide current

When a decision changes, record its rationale on the page that owns it.
After implementation, check the behavior against the source and tests.
Use [the repository instructions](../AGENTS.md#project-knowledge) to update
affected pages through OpenWiki before delivery. Codex checks for missed
updates on Sundays.
