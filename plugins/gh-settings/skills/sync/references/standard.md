# GitHub Governance Standard

## Scope And Authority

Use the authorized GitHub host, accounts, repositories, and mutation scopes.
Inventory all targets, including private, archived, and template repositories.
Check identity, permissions, plan, and billing where they affect the profile.

Use protected credentials and supported machine interfaces. Use a permitted
browser session only for a control without a sufficient machine route. A new
login needs permission.

Apply organization enforcement and defaults first where authorized, then
repository settings. Keep higher scopes read-only. Account for inherited
controls and documented override precedence. Avoid duplicating enforced
parent settings. Remove equivalent local overrides only after verifying
effective inheritance from the replacement.

## Security Profiles

When attaching a parent configuration, preserve any active, authorized
advanced CodeQL setup. Use the supported advanced-setup allowance if needed.

- **Maximum-free public.** Include Code Security, CodeQL, Secret Protection,
  push protection, dependency graph, Dependabot alerts and security updates,
  private vulnerability reporting, and applicable free dependent features.
- **Free private.** Enable only features free on the current plan, including
  dependency graph and Dependabot alerts and security updates where supported.
  Disable Code Security, Secret Protection, CodeQL, secret scanning, push
  protection, and paid dependent features unless separately authorized.
  Limit malware alerts to supported ecosystems. Keep delegated dismissal off
  when it requires a paid product.
- **Code Quality.** This product is separate from CodeQL and Code Security.
  Keep it off on public and private repositories for no-extra-cost profiles.
  Where supported, set `No repositories` with `Enforce access`. The default
  alone allows opt-ins. Verify repository analysis is off. Never enable Code
  Quality to expose a control or verify settings.

### Prevent Additional Charges

Preserve the authorized subscription and confirmed free features. New paid
products or metered charges need authorization, including dependent Actions,
storage, and AI workloads. Trials, discounts, included quotas, and public
visibility cannot establish free use. If billing is uncertain, report the risk
and do not enable the feature.

Within scope, disable unapproved paid products and prevent re-enablement
through parent enforcement. For retained metered services, verify a supported
zero-paid-spend stop while preserving included usage where possible.

Check current [budget support](https://docs.github.com/en/billing/concepts/budgets-and-alerts)
for the product and SKU, units, scope, exclusions, and stop-usage enforcement.
Alerts alone cannot cap usage. Check [Code Quality controls](https://docs.github.com/en/code-security/how-tos/maintain-quality-code/disable-code-quality)
separately. Do not assume a Code Quality budget exists or a GHAS budget
disables existing paid features.

Account-wide audits include billable usage. Removing people or repository
access needs separate authority. Verify effective product state, restrictions
on re-enablement, and current-period net charges separately. Account for
reporting delays and usage before controls took effect. Report remaining
charges and gaps. Settings and partial or missing usage records cannot
establish a monthly total or guarantee zero future charges.

### Automatic Dependency Submission

This separate Actions workload requires its own checks for dependency graph,
Actions, ecosystem, runner, and billing. The Dependabot runner setting does
not control it. Prefer free Dependabot graph jobs where they take precedence.

For maximum-free public repositories, enable automatic submission with the
standard runner after confirming free usage. For private repositories, keep
it disabled unless the user accepts Actions usage and possible charges.
Report enabled settings with no effect if no supported manifest exists.

### Dependabot Defaults

Prefer organization defaults for grouped security updates. `dependabot.yml`
groups override repository settings, which override organization defaults.
Grouping needs the dependency graph, alerts, and security updates. It can
replace open pull requests.

Use standard GitHub runners and GitHub-hosted runners for public repositories.
A labeled runner must match exactly, be eligible, and be available. A settings
request does not require creating runner infrastructure.

## Rulesets And Protection

Inspect effective parent and repository rulesets separately, including bypass
semantics and relevant branch protection. Before activating parent PR rules,
establish an allowed merge path for every target. Do not weaken inherited
protection or widen bypass access beyond the approved change.

For a zero-local-ruleset profile, decide separately for each local ID.

- **Migrate.** Create and verify equivalent parent targets, refs, rules,
  bypass actors, and enforcement before deleting retained local protection.
- **Retire.** Obtain user acceptance of the specific protection loss. Verify
  the retained parent baseline and delete only the approved ID. Do not add
  teams, roles, apps, or adapters to preserve retired semantics.

A user-specific bypass can lack an equivalent parent actor. Verify eligibility
and access before proposing a replacement. Secret teams are ineligible.
Preserve the local rule and report the gap if retained access has no equivalent.
Changes to identity groups require exact authority.

### Merge-Commit-Only Profile

Set `allow_merge_commit: true`, `allow_squash_merge: false`, and
`allow_rebase_merge: false` in each repository. Where supported, also enforce
`allowed_merge_methods: ["merge"]` in the parent PR rule. This leaves
repository toggles independent. Resolve effective `required_linear_history`
conflicts before activation with authority for the exact object. Preserve
merge title and message defaults unless requested.

## Other Settings

Use supported parent controls for release immutability, web commit signoff,
Projects, Actions, and product policies. Commit comment defaults can have
repository overrides. Keep Actions changes within scope.

Check requested repository settings for Issues, Wikis, Discussions,
Sponsorships, pull request availability and creation, merge options, branch
update suggestions, auto-merge, head branch deletion, and linked issue
closure. Visibility changes and funding files require their own authority.

## Preview And Reconciliation

Before live writes, show exact targets, current and desired values, material
parent effects, planned interface, charges, and destructive object IDs. Flag
unknown and conditional changes. Include the separate prerequisites and
billing impact of automatic dependency submission where applicable.

Refresh material state before writing. If a prerequisite exposes a control,
check its actual state before applying dependent changes. Correct the preview
when material state changes. Retain existing authority for covered changes.
Request more only for targets, scopes, products, charges, destructive
objects, or values outside that authority.

Suspend further writes to an affected target until authoritative readback
resolves any uncertain result. Verify changed controls and effective repository
state after parent changes. Check security configuration fields, enforcement,
defaults, and actual repository attachments. Require successful terminal
attachment. Never enable a paid product to force attachment.

## Completion

Report material changes, effective remaining drift, paid or unavailable
exceptions, and supporting evidence. Report ruleset migrations and deletions
by ID. Verify zero local rulesets per target when the profile requires it.
Claim reconciliation only after authoritative readback confirms all applicable
values and no unresolved write remains. Otherwise state the gap.

## Provider References

Check current GitHub guidance on billing, override precedence, attachment
compatibility, and automatic dependency submission prerequisites.

[Organizations](https://docs.github.com/en/rest/orgs/orgs) ·
[Repositories](https://docs.github.com/en/rest/repos/repos) ·
[Rulesets](https://docs.github.com/en/rest/repos/rules) ·
[Security configurations](https://docs.github.com/en/rest/code-security/configurations) ·
[Actions permissions](https://docs.github.com/en/rest/actions/permissions) ·
[GraphQL](https://docs.github.com/en/graphql/reference)
