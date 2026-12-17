# ACG Box macOS Release Standard

## Scope And Authority

Repository write authority covers migration and normalization. A release needs
authority for the exact repository, version, commit, tag push, and publication
procedure. Check coverage separately for installation, environment approvals,
account agreements, certificate or Sparkle key changes, secrets, tag movement,
release deletion, and exceptional recovery. Preserve authority across follow-ups.

Bind the build to the approved annotated tag, commit, and product version.
Run repository checks before accessing signing credentials. Use the configured
secret provider and confine secrets to their consumers. Keep private material
out of source, logs, reports, caches, and artifacts. Verify public downloads
against the approved release.

## Installer PKG Releases

Use the repository's local or CI release commands and expected assets. If it
only builds test packages, report the missing public procedure before signing.
Verify the Team ID and Developer ID Application signatures on executable
payloads. Require a Developer ID Installer signature on each distribution PKG.

Submit each signed PKG to Apple. Retain its submission ID, upload SHA-256,
and signed inputs through recovery and verification. After acceptance, staple
that PKG. Require `xcrun stapler validate`, `pkgutil --check-signature`, and
`spctl --assess --type install` to pass. Hash the stapled bytes. Publish all
declared assets through the repository's publisher, including any uninstaller.

For authorized installation, use the verified public download, preserve user
settings, and verify the installed version and repository runtime criteria.

## Notarization Recovery

For HTTP 403 `FORBIDDEN.REQUIRED_AGREEMENTS_MISSING_OR_EXPIRED`, use the
existing team credentials for a read-only check. Run `xcrun notarytool history`
before submission or `xcrun notarytool info <submission-id>` for an existing
submission. History access alone cannot establish submission acceptance.

Match the signing Team ID to the Apple Developer membership. Check the current
Program License Agreement and Account Holder notices. Check agreement status
on the App Store Connect Business page. The Paid Apps Agreement covers paid
App Store sales and in-app purchases. Free Developer ID downloads on GitHub
do not require it. Xcode login alone cannot confirm agreement status.
Direct the Account Holder to any outstanding applicable notice.
[Apple account access](https://developer.apple.com/help/account/access/resolving-access-issues/) ·
[App Store Connect agreements](https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements/)

If the agreement is active, retry the read-only check with a bounded wait
for propagation. Report persistent 403 errors with team, code, and stage.
Preserve credentials and release state.

After interruption, reconcile each artifact with Apple before resubmission.
Resume a saved ID only when source and upload digest match. If the submission
cannot be identified, keep the signed bytes and report the ambiguity.
Continue pending waits by ID. Inspect rejection logs. For accepted submissions,
verify the log and upload digest, then finish ticket and public asset checks.
Reuse verified assets when another package needs recovery.

## Sparkle ZIP Releases

This contract covers one regular Sparkle-enabled macOS app. Treat Apple
Development, Personal Team, ad hoc signing, missing timestamps or notarization,
and Open Anyway as migration gaps.

### Target Repository Adapter

The target repository owns implementation, tests, and publication. Keep app
and bundle identity, platform minimum, architecture, version owners, build
number policy, assets, URLs, Sparkle pins and public key, entitlements, Team ID,
Developer ID selector, tools, build and test commands, reviewer policy, and
tag restrictions there. GitHub Actions must use checked-in workflows and
programs that run independently of installed Codex plugins.

### Immutable Source

Use one validator for annotated stable `vX.Y.Z` tags with decimal components
and no leading zeros or suffixes. Require a direct commit reachable from
canonical `main`. Bind the workflow repository, ref, event commit, checkout,
tag commit, and canonical remote across privileged jobs. Match all declared
app, workspace, lockfile, and bundle versions. Pin official Sparkle source,
version, and revision. Disable automatic package resolution in release builds.

Validate before tag push. New candidates must advance every remote stable tag
and public stable release. The workflow never creates tags. Never move a
remote tag or reuse it for different source. Fix source defects on `main`
and release a new version.

### Workflow And Publisher Isolation

Use one tag-triggered workflow. The Linux publisher requires both Linux
source validation and native macOS tests and packaging to pass. Use the
repository's supported GitHub-hosted ARM64 macOS runner and tool versions.
Routine PR and `main` CI can follow repository policy, including Linux-only CI.

Default to `contents: read`. Only the publisher gets `contents: write`.
Require `persist-credentials: false` on checkout, reviewed immutable action
SHAs, job timeouts, and one global `release` concurrency group with
`cancel-in-progress: false`.

Run the publisher in the repository's protected `release` environment.
Restrict it to authorized stable tags and apply the selected reviewer policy.
Give the publisher only the ephemeral `GITHUB_TOKEN`, validated assets,
and public metadata. Exclude persistent release secrets and Apple or Sparkle
credentials. Keep publisher `--dry-run` validation local and offline. Do not
add separate preparation, dry-run, or manual publication workflows.

### Secret And Key Topology

Shared organization secrets are `ACG_MACOS_DEVELOPER_ID_APPLICATION_P12_BASE64`,
`ACG_MACOS_DEVELOPER_ID_APPLICATION_P12_PASSWORD`, `ACG_MACOS_NOTARY_API_KEY_ID`,
`ACG_MACOS_NOTARY_API_ISSUER_ID`, and `ACG_MACOS_NOTARY_API_PRIVATE_KEY_P8`.
Accept `all` or `selected` if the target repository has effective access.
Keep a working selected scope. Reject same-name repository or environment
overrides. Use one team App Store Connect API key set with `notarytool`.
Do not use Apple ID or app-specific passwords.

Each app owns a repository secret such as `<APPLICATION>_SPARKLE_PRIVATE_ED_KEY`.
Never share keys between apps or use a generic organization or environment
`SPARKLE_PRIVATE_ED_KEY`. Before generating the appcast, match the private key
to the checked-in public key embedded in the app. Use Sparkle's stdin key
interface when available.

### Build And Signing

Complete credential-free tests and the unsigned build before exposing Apple
or Sparkle secrets to packaging. Isolate temporary staging. Import a P12 with
one Developer ID Application identity and its private key. Derive the identity
from the temporary keychain. Never store its label as a secret. Require one
usable identity matching the repository selector and Team ID. An Xcode account
or Apple Development certificate cannot establish Developer ID eligibility.

Make the temporary keychain the sole user search-list keychain and default
before changing its key partition list. On every exit, including failure and
cancellation, restore and verify the original search list and default before
deleting the temporary keychain. Remove private temporary material.

Stage one app matching the declared identity, versions, feed, public key,
architecture, deployment minimum, and update settings. Resolve Sparkle's
`Versions/Current` to a safe direct child of `Versions`. Validate its expected
executable graph. Sign known binaries and nested bundles inside out, then the
outer app. Never use `codesign --deep` for signing.

Match each signed component to the declared Developer ID identity and Team ID.
Verify its authority, Hardened Runtime, secure timestamp, and approved
entitlements.
Outer `get-task-allow` or `disable-library-validation` needs a narrow repository
exception supported by current Apple requirements. Verify the complete graph
and require the equivalent of `codesign --verify --deep --strict --verbose=2`
on the final bundle.

### Notarization And Final Assets

1. Create a separate upload ZIP from the verified signed app. Submit it with
   the team API key and a bounded wait. Record the submission ID with its
   source commit and upload SHA-256. Require `Accepted` from submission and
   `notarytool info`. Read the log. Reject errors and report material warnings.
2. Staple the original app. Validate its ticket, repeat strict signature
   checks, and require Gatekeeper acceptance.
3. Create the public ZIP from the stapled app. Validate archive structure
   before extraction and verify the extracted app. Generate the Sparkle
   signature, appcast, and checksum from those exact final bytes.

Never publish the upload ZIP or change the final ZIP after signing and hashing.
Publish exactly three assets, excluding GitHub-generated source links.

- Repository-named ZIP with one expected `.app` root.
- `appcast.xml` with canonical release and download URLs, version, platform
  minimum, final ZIP byte length, and Ed25519 signature verified against
  the checked-in public key.
- Repository-named lowercase SHA-256 checksum file for that ZIP.

### Draft Publication And Recovery

Validate local assets before GitHub writes. Reject duplicate same-tag releases
and conflicting public state. Create or reuse one private draft for the tag
and replace its assets with the exact three files.

Verify the draft and uploads by metadata and downloaded bytes, including
canonical URLs, sizes, GitHub SHA-256 digests, and artifact validity. Recheck
the annotated tag, commit, `main` ancestry, and version advance. Publish once
with `draft=false` and `make_latest=true`. Reconcile uncertain results against
authoritative state before further writes. Report unresolved status without
assuming the release is private or public.

Public same-tag reruns are read-only. Verify original metadata and downloads.
Skip the version advance check. Never replace public assets or compare them
to a fresh rebuild, whose archive metadata can differ.

Use the target runbook and [notarization recovery](#notarization-recovery).
Never bypass approval or notarization. Routine recovery excludes manual
publication of a failed draft and deletion of a public release.

### Trust-Root Changes

Protect recovery access for the Developer ID certificate and each app's
Sparkle key. Routine releases never create or rotate them. Never change both
in one update. For an authorized rotation, follow current Sparkle guidance
and test upgrades from supported versions before retiring old trust material.
A `SUVerifyUpdateBeforeExtraction` migration requiring a signed DMG falls
outside this ZIP procedure. Use staged migration from DSA to Ed25519.

### Acceptance

Test changed repository behavior against the applicable contract. Live
acceptance requires the exact pipeline revision, successful workflow,
immutable tag, and latest public stable release. Verify downloaded hashes,
appcast signature and metadata, extracted app identity and version, stapled
ticket, complete signature graph, and Gatekeeper acceptance. Run authorized
repository-required app or update checks. Report missing live evidence.
Local tests alone cannot establish a successful release.

### Provider References

Check current provider guidance for implementation details.

[Developer ID](https://developer.apple.com/help/account/certificates/create-developer-id-certificates/) ·
[Notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) ·
[Custom workflows](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow) ·
[Sparkle publishing](https://sparkle-project.org/documentation/publishing/) ·
[Key migration](https://sparkle-project.org/documentation/eddsa-migration/) ·
[GitHub workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) ·
[Environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) ·
[Releases](https://docs.github.com/en/rest/releases/releases) ·
[Assets](https://docs.github.com/en/rest/releases/assets)
