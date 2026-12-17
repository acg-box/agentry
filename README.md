<div align="center">

# Agentry

Skills, standards, and workflows for agents.

Agentry publishes ACG Box engineering practices as small, reusable Codex plugins.

[![License](https://img.shields.io/badge/License-GPLv3%20only-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-experimental-f59e0b.svg)](VERSION)

</div>

## Plugins

| Skill | When to use it |
| --- | --- |
| [`$gh-settings:sync`](plugins/gh-settings/skills/sync/SKILL.md) | Audit or reconcile GitHub governance. |
| [`$acg-release:macos`](plugins/acg-release/skills/macos/SKILL.md) | Release an ACG Box macOS app or installer on GitHub. |
| [`$automation:audit`](plugins/automation/skills/audit/SKILL.md) | Inspect Codex schedules and possible conflicts without changes. |
| [`$automation:manage`](plugins/automation/skills/manage/SKILL.md) | Design schedules or change authorized tasks. |
| [`$dogfood:test`](plugins/dogfood/skills/test/SKILL.md) | Try a product with a fresh tester and retest requested fixes. |

## Install

Add the marketplace and install only the plugins you need.

```sh
codex plugin marketplace add acg-box/agentry --ref main
codex plugin add gh-settings@acg-box
codex plugin add acg-release@acg-box
codex plugin add automation@acg-box
codex plugin add dogfood@acg-box
```

Installation grants no permission to change a repository, account, or schedule.
See the [privacy policy](PRIVACY.md).

## Develop

Each directory under `plugins/` ships as a unit. Development assets live in
`dev/`. See [repository guidance](AGENTS.md) and [OpenWiki operations](openwiki/operations.md)
for maintenance and validation.

Run `cargo make check` with Python 3, cargo-make, Taplo, and ripgrep.
