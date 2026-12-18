---
type: Operations Guide
title: Install And Validation
description: Installation, repository checks, plugin validation, CI behavior, and release boundaries for repository plugins.
tags: [operations, validation, plugins, github-settings, acg-release, macos-release, release]
openwiki:
  roles: [operations, testing, delivery]
  change_kinds: [validation, public-api, release]
  source_paths: [Makefile.toml, .taplo.toml, .github/workflows/check.yml, .agents/plugins/marketplace.json, plugins/acg-release/.codex-plugin/plugin.json, VERSION, PRIVACY.md]
  symbols: [check, lint, fmt, test, Check, acg-release, macos, acg-box]
  test_paths: [Makefile.toml, .github/workflows/check.yml]
  invariants: [The Check workflow runs the same cargo make check command as local validation.]
  validation_commands: [cargo make check]
sources:
  - id: openwiki-source-8e7150eb410f39fb723ea62d
    resource: repo://.agents/plugins/marketplace.json
  - id: openwiki-source-e05e3253cc972e8bd548b5cf
    resource: repo://.github/workflows/check.yml
  - id: openwiki-source-2247773261a97b4a4c69e19f
    resource: repo://dev/plugins/automation/scripts/run_behavior_benchmark.py
  - id: openwiki-source-352052fb3c274df88edd6621
    resource: repo://dev/plugins/automation/tests/test_automation_benchmark.py
  - id: openwiki-source-65a1af4841ff5776ff2ba4b6
    resource: repo://dev/plugins/automation/tests/test_package_boundary.py
  - id: openwiki-source-c8b1a2a9f2113ec43d4066da
    resource: repo://Makefile.toml
  - id: openwiki-source-af1b995411f58f4a90794b96
    resource: repo://plugins/acg-release/.codex-plugin/plugin.json
  - id: openwiki-source-8c2e488cb190ab33220905a0
    resource: repo://plugins/automation/.codex-plugin/plugin.json
  - id: openwiki-source-c9b26c1c7a70b8abe64aff33
    resource: repo://plugins/dogfood/.codex-plugin/plugin.json
  - id: openwiki-source-76d8051b07974472959e6838
    resource: repo://plugins/gh-settings/.codex-plugin/plugin.json
  - id: openwiki-source-23775c3de52f3ab95a13cb8b
    resource: repo://README.md
  - id: openwiki-source-94e7bca26bc3525581ff6cdf
    resource: repo://VERSION
generated: { by: "codex", at: "2026-12-18T09:43:14.597Z" }
verified:
  - by: openwiki/0.10.0
    at: 2026-12-18T09:43:14.597Z
---

# Install And Validation

## Install

Add the Git marketplace and install the optional plugins you need.

```sh
codex plugin marketplace add acg-box/agentry --ref main
codex plugin add gh-settings@acg-box
codex plugin add acg-release@acg-box
codex plugin add automation@acg-box
codex plugin add dogfood@acg-box
```

The marketplace entries at `.agents/plugins/marketplace.json` resolve all four
local plugin sources. Installation is separate from validation. Use a
fresh task to verify that Codex loaded a newly installed version.

## Repository Checks

Use Python 3, `cargo-make`, Taplo, and ripgrep for the repository check.

```sh
cargo make check
```

`cargo make check` runs `lint`, `fmt` and `test` in order. Review the diff
after it runs. The command does not install plugins, deploy software or
publish a release.

| Task | Action |
| --- | --- |
| `cargo make lint` | Normalize the marketplace and each `plugins/*/.codex-plugin/plugin.json` file. Reject duplicate JSON keys. |
| `cargo make fmt` | Format `.taplo.toml`, `Makefile.toml` and `rust-toolchain.toml` with Taplo. |
| `cargo make test` | Run `test-automation`, including the Python package boundary tests. |

The tests use temporary fixtures. The benchmark command tests need `rg`
from ripgrep. They do not use a real scheduler.

## Plugin Boundary Checks

Use the available Plugin Creator and Skill Creator validators for each
changed plugin and skill. Check that the marketplace source, manifest,
skill metadata, invocation ID, and linked references agree. Read back the
installed plugin in a fresh task. A label change such as Dogfooding leaves
`$dogfood:test` available to existing callers.

The runtime directory is the installable unit. Keep tests, benchmarks, and
synthetic inputs under `dev/`. The [package tests](../dev/plugins/automation/tests/test_package_boundary.py)
compare the marketplace with the plugin directories. They also check paths,
versions, runtime files, and links. The
[benchmark tests](../dev/plugins/automation/tests/test_automation_benchmark.py)
also check that the isolated environment receives both Automation skills.

## CI And Release

The `Check` workflow in `.github/workflows/check.yml` runs on pull requests targeting
`main`, pushes to `main`, and merge queues. It grants `contents: read`, uses one
Ubuntu job with a five-minute timeout, installs `cargo-make`, Taplo, and ripgrep, and
runs `cargo make check`. Pull-request runs may be canceled when superseded. The `main` runs
are not canceled.

`VERSION` is `0.1.3`. Change it and every plugin manifest together only for an explicit
release. This repository has no publication workflow. Full verification or plugin
installation does not authorize publishing, deploying, or changing CI policy.

The plugins' privacy boundary is documented in [`PRIVACY.md`](../PRIVACY.md).
Automation includes a local read-only analyzer. The other plugins contain
instructions only. All manifests point consumers to that policy.

## Change-Safety Matrix

| Change | Narrow check | Escalate when |
| --- | --- | --- |
| TOML task or formatting configuration | `cargo make check` | task names or workflow behavior changes |
| Plugin metadata or path | Plugin Creator validator plus `cargo make check` | marketplace or consumer installation changes |
| Skill front matter or invocation metadata | Skill Creator validator | a namespaced skill resolution changes |
| Standard guidance | Skill Creator validator | release version, public prompt, or install surface changes |
| CI workflow | `cargo make check` | permissions, triggers, action pins, or release behavior changes |
