---
name: macos
description: Audit or publish acg-box Developer ID releases on GitHub. Covers Sparkle app ZIPs, signed installer PKGs, and recovery from interrupted Apple notarization.
---

# ACG Box macOS releases

Confirm the canonical `acg-box` owner and a supported release format before
accessing signing material. The target repository owns the product identity,
commands, tests, and publisher. Keep work read-only where authority is unclear.

Apply [release authority](references/standard.md#scope-and-authority) and the
relevant [Sparkle ZIP](references/standard.md#sparkle-zip-releases) or
[installer PKG](references/standard.md#installer-pkg-releases) contract.
Use [notarization recovery](references/standard.md#notarization-recovery)
for agreement errors or uncertain submissions.
