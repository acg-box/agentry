# ACG Box macOS Release Standard

## Scope And Authority

An authorized release can include the tag push and publication for the exact
repository, commit, and version. Repository edits alone do not authorize a
release. Installation, environment approvals, account agreements, changes to
trust material, tag movement, release deletion, and exceptional recovery need
authority for those actions.

Bind each build to its annotated tag and product version. Complete repository
checks before accessing signing credentials. Keep secrets confined to the
authorized consumer and out of logs, caches, and artifacts. Verify downloaded
public assets against the approved release before claiming success.

## Installer PKG Releases

Use the repository's public release procedure, local or CI. A test-only build
cannot authorize signing. Require the expected Team ID, Developer ID
Application signatures on executable payloads, and Developer ID Installer
signatures on distribution packages, including any uninstaller.

Each signed PKG needs its Apple submission ID and upload SHA-256. After
acceptance, staple the same package. Require ticket validation, signature
verification, and Gatekeeper install assessment. Public hashes cover the
stapled bytes. Retain receipts and signed inputs through verification.

For authorized installation, use the verified public download, preserve
settings, and verify installed version and runtime behavior.

## Notarization Recovery

For `FORBIDDEN.REQUIRED_AGREEMENTS_MISSING_OR_EXPIRED`, match the signing
Team ID to Apple membership and the applicable agreement notice. Refer any
outstanding team agreement to the Account Holder. Distinguish
Developer ID distribution from paid App Store sales. Check
[account access](https://developer.apple.com/help/account/access/resolving-access-issues/)
and [agreement status](https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements/).

Use existing credentials for read-only history or submission checks. Allow
bounded propagation time for active agreements. Report persistent 403 errors
with the team, code, and stage. Preserve credentials and release state.

After interruption, reconcile each submission by ID, source, and upload
digest before resubmission. Keep signed bytes if the result is ambiguous.
Resume pending submissions by ID, inspect rejection logs, and verify accepted
logs and digests. Preserve completed assets. History access alone cannot
establish acceptance.

## Sparkle ZIP Releases

This contract covers one Sparkle-enabled macOS application. The repository
defines bundle identity, versions, architecture, deployment minimum, feed,
entitlements, keys, Team ID, tools, asset names, and URLs. Its checked-in
release workflow must run independently of installed plugins.

### Immutable Source

Accept annotated stable `vX.Y.Z` tags with decimal components and no leading
zeros or suffixes. Require a direct commit reachable from canonical `main`.
Bind the repository, ref, event, checkout, tag, and all declared version
owners across jobs. Pin official Sparkle source, version, and revision with
automatic resolution disabled.

Validate new candidates before tag push and publication. They must advance
all remote stable tags and public stable releases. The workflow never creates
or moves tags. Source fixes require a new version from `main`.

### Workflow And Publisher Isolation

One tag workflow binds Linux validation and native macOS tests and packaging
to a Linux publisher. Require reviewed immutable action SHAs, checkout without
persisted credentials, job timeouts, and a global `release` concurrency group
with cancellation disabled. Use a supported GitHub-hosted ARM64 macOS runner.

Only the publisher gets `contents: write`. Its protected `release` environment
restricts tags and reviewers. It receives the ephemeral `GITHUB_TOKEN`,
validated assets, and public metadata only. Keep dry runs local and offline.
No parallel publication lane or manual bypass.

### Secret And Key Topology

Shared organization secrets are `ACG_MACOS_DEVELOPER_ID_APPLICATION_P12_BASE64`,
`ACG_MACOS_DEVELOPER_ID_APPLICATION_P12_PASSWORD`, `ACG_MACOS_NOTARY_API_KEY_ID`,
`ACG_MACOS_NOTARY_API_ISSUER_ID`, and `ACG_MACOS_NOTARY_API_PRIVATE_KEY_P8`.
Require effective repository access without widening selected scope. Reject
same-name repository or environment overrides. Use team API credentials
with `notarytool`.

Each app has its own repository Sparkle private Ed25519 key. Verify it against
the checked-in public key embedded in the app. Prefer stdin for key input.
Protect recovery ownership. Rotation needs explicit approval and update tests
from supported versions. Change only one trust root at a time. Follow staged
DSA migration guidance. A migration requiring a signed DMG falls outside
the ZIP contract.

### Build And Signing

Complete tests and the unsigned build before exposing Apple or Sparkle secrets.
Isolate staging. Use a temporary keychain with exactly one valid Developer ID
Application identity for the expected team. Set it as sole search keychain
and default before changing key partitions. Restore and verify the original
search list and default on every exit before removing temporary material.

Check the staged app against repository identity and update settings.
Resolve Sparkle's `Versions/Current` to a direct child. Sign validated nested
code inside out without `codesign --deep`. Require strict full verification,
Hardened Runtime, secure timestamps, correct team and authority, and approved
entitlements. Outer `get-task-allow` or `disable-library-validation` needs
a narrow documented exception.

### Notarization And Final Assets

The separate upload ZIP must contain the verified signed app. Require a
bounded wait, matching `Accepted` submission and `notarytool info` results,
and a log free of errors. Report material warnings. Staple the original app
and verify ticket, signatures, and Gatekeeper acceptance before final packaging.

Only three uploaded assets belong in the public release.

- Final ZIP with one expected app root. Verify archive structure before
  extraction and check the extracted app. Never publish the upload ZIP.
- `appcast.xml` with canonical URLs, version, platform minimum, ZIP byte
  length, and Ed25519 signature verified against the app's public key.
- Lowercase SHA-256 checksum file for the exact final ZIP.

The ZIP bytes are immutable after signing and hashing.

### Draft Publication And Recovery

Use one private draft per tag after local validation. Reject duplicate releases
and conflicting public state. Require the exact three assets, matching sizes,
URLs, GitHub digests, downloaded bytes, and valid source bindings before a
single publication with `draft=false` and `make_latest=true`.

Reconcile uncertain results before further writes. Public reruns are read-only.
Verify the original metadata and downloads without applying the new-version
check or comparing a fresh rebuild. Never bypass approvals or notarization.
Live acceptance requires the exact successful workflow, immutable tag, latest
public stable release, and verified public assets, including the extracted
app's identity, ticket, signature graph, and Gatekeeper result.

### Provider References

[Developer ID](https://developer.apple.com/help/account/certificates/create-developer-id-certificates/) ·
[Notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) ·
[Custom workflows](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow) ·
[Sparkle publishing](https://sparkle-project.org/documentation/publishing/) ·
[Key migration](https://sparkle-project.org/documentation/eddsa-migration/) ·
[GitHub workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) ·
[Environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) ·
[Releases](https://docs.github.com/en/rest/releases/releases) ·
[Assets](https://docs.github.com/en/rest/releases/assets)
