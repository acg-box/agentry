---
name: macos
description: Audit, migrate, or publish acg-box macOS Developer ID releases on GitHub. Covers Sparkle app ZIPs, signed installer PKGs, and recovery from interrupted Apple notarization.
---

# macOS Releases

Confirm the canonical `acg-box` owner from the remote and GitHub metadata.
Match the declared product and assets to a supported Sparkle ZIP or installer
PKG release. If the owner is unconfirmed or the format is unsupported or
unclear, stop before accessing signing material and report the gap.
Keep work read-only where authority is unclear.

Apply [release authority](references/standard.md#scope-and-authority) and the
relevant [Sparkle ZIP](references/standard.md#sparkle-zip-releases) or
[installer PKG](references/standard.md#installer-pkg-releases) contract.
Use [notarization recovery](references/standard.md#notarization-recovery)
for agreement errors or uncertain submissions.
