<div align="center">

# Agentry

Skills, standards, and workflows for agents.

Agentry publishes ACG Box engineering practices as small, reusable Codex plugins.

[![License](https://img.shields.io/badge/License-GPLv3%20only-blue.svg)](https://spdx.org/licenses/GPL-3.0-only.html)
[![Status](https://img.shields.io/badge/Status-experimental-f59e0b.svg)](VERSION)

</div>

## Feature Highlights

### Plugins

| Skill | When to use it |
| --- | --- |
| [`$gh-settings:sync`](plugins/gh-settings/skills/sync/SKILL.md) | Audit or reconcile GitHub governance. |
| [`$acg-release:macos`](plugins/acg-release/skills/macos/SKILL.md) | Release an ACG Box macOS app or installer on GitHub. |
| [`$automation:audit`](plugins/automation/skills/audit/SKILL.md) | Inspect Codex schedules and possible conflicts without changes. |
| [`$automation:manage`](plugins/automation/skills/manage/SKILL.md) | Design schedules or change authorized tasks. |
| [`$dogfood:test`](plugins/dogfood/skills/test/SKILL.md) | Try a product with a fresh tester and retest requested fixes. |

## Status

The plugins are experimental. See [VERSION](VERSION) for the current release.

## Workspace Posture

Each directory under [plugins/](plugins/) ships as a unit. The [dev/](dev/)
directory contains the development assets.

## Usage

### Install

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

## Development

See [repository guidance](AGENTS.md) and [OpenWiki operations](openwiki/operations.md)
for maintenance and validation.

Run `cargo make lint` to normalize the JSON manifests. Run `cargo make fmt` to format TOML.
Run `cargo make test` for the Python tests or `cargo make check` for all three tasks.

## Support Me

If you find this project helpful and would like to support its development, you can buy me a coffee!

Your support is greatly appreciated and motivates me to keep improving this project.

- **Fiat**
    - [Ko-fi](https://ko-fi.com/hack_ink)
    - [Afdian](https://afdian.com/a/hack_ink)
- **Crypto**
    - **Bitcoin**
        - `bc1pedlrf67ss52md29qqkzr2avma6ghyrt4jx9ecp9457qsl75x247sqcp43c`
    - **Ethereum**
        - `0x3e25247CfF03F99a7D83b28F207112234feE73a6`
    - **Polkadot**
        - `156HGo9setPcU2qhFMVWLkcmtCEGySLwNqa3DaEiYSWtte4Y`

Thank you for your support!

## Appreciation

We would like to extend our heartfelt gratitude to the following projects and contributors:

- The Rust community for their continuous support and development of the Rust ecosystem.

## Additional Acknowledgements

- TODO

---

<div align="right">

### License

<sup>Licensed under [GPL-3.0-only](LICENSE).</sup>

</div>
