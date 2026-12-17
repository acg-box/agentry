---
name: macos
description: Audit, migrate, or publish acg-box macOS Developer ID releases on GitHub. Covers Sparkle app ZIPs, signed installer PKGs, and recovery from interrupted Apple notarization.
---

# macOS Releases

Confirm the canonical `acg-box` owner from the remote and GitHub metadata.
Use the target repository's product and assets to identify the release format.
If either check fails, report the gap and leave signing material untouched.
Keep work read-only where authority is unclear.

Apply [release authority](references/standard.md#scope-and-authority) and the
relevant [Sparkle ZIP](references/standard.md#sparkle-zip-releases) or
[installer PKG](references/standard.md#installer-pkg-releases) contract.
Use [notarization recovery](references/standard.md#notarization-recovery)
for agreement errors or uncertain submissions.
