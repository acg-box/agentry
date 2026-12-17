# GitHub Governance Standard

## Scope And Authority

Use the authorized host, accounts, and complete in-scope inventory, including
private, archived, and template repositories. Use protected credentials and
supported APIs. Limit browser use to missing controls in a permitted session.
A new login needs permission.

Enforced parent policy can replace local settings once effective inheritance
is verified. Defaults permit local overrides. Keep changes to the requested
controls. Visibility, membership, funding files, identity groups, and runner
infrastructure require their own authority.

## Security Profiles

- **Maximum-free public.** Include free Code Security, CodeQL, Secret
  Protection, push protection, private vulnerability reporting, dependency
  graph, and Dependabot alerts and security updates where supported. Preserve
  advanced CodeQL setups when attaching parent configurations.
- **Free private.** Keep the free dependency graph, Dependabot alerts and
  security updates where supported. Exclude paid features, Code Security,
  Secret Protection, CodeQL, secret scanning, and push protection unless
  separately approved. Respect ecosystem limits on malware alerts and paid
  requirements for delegated dismissal.
- **Code Quality.** This separate product stays off in both profiles.
  Where supported, use `No repositories` with `Enforce access` and verify
  repository analysis is off. Never enable a paid product for inspection.

### Prevent Additional Charges

Preserve the subscription and included usage. Unapproved charges include
dependent Actions, storage, and AI usage. Trials, discounts, quotas, and
visibility alone cannot establish free use. Within scope, disable unapproved
paid products and prevent re-enablement where supported.

For retained metered services, verify a zero-paid-spend stop for the specific
SKU, scope, units, and exclusions. Alerts alone cannot cap usage. Check
[budget support](https://docs.github.com/en/billing/concepts/budgets-and-alerts)
and [Code Quality controls](https://docs.github.com/en/code-security/how-tos/maintain-quality-code/disable-code-quality)
separately. A budget alone cannot establish effective product state.

Account-wide audits include billable usage. Report product state, restrictions
on re-enablement, and current-period net charges separately. Account for
reporting lag and earlier usage. Flag uncovered costs and uncertain billing.

### Automatic Dependency Submission

This separate Actions workload depends on the graph, ecosystem, manifests,
runner, and billing. The Dependabot runner setting does not control it.
Prefer free Dependabot graph jobs where applicable. The public baseline uses
standard runners after confirming free usage. Private repositories require
acceptance of possible Actions charges. Flag enabled but ineffective settings.

### Dependabot Defaults

Prefer organization grouping defaults. `dependabot.yml` group rules take
priority over repository settings, which override organization defaults.
Grouping needs graph, alerts, and security updates and can replace open PRs.
Prefer standard GitHub runners, GitHub-hosted for public repos. A labeled
runner must be eligible and available.

## Rulesets And Protection

Account for inherited rules, local rules, bypasses, and branch protection.
A zero-local-ruleset profile requires an explicit decision for each local ID.

- **Migrate.** Verify equivalent parent targets, refs, rules, bypass actors,
  eligibility, and enforcement before deleting the local rule. Preserve the
  rule if equivalent access is impossible. Secret teams are ineligible.
- **Retire.** The user accepts the disclosed protection loss. Verify the
  retained parent baseline and remove only the approved ID.

### Merge-Commit-Only Profile

Each target must retain a valid merge path. Set `allow_merge_commit` to true
and `allow_squash_merge` and `allow_rebase_merge` to false. Where supported,
also enforce `allowed_merge_methods: ["merge"]` in the parent PR rule. This
leaves repository toggles independent. Resolve `required_linear_history`
conflicts within exact authority before activation. Preserve title and message
defaults unless requested.

## Preview And Reconciliation

Show targets, current and desired values, parent effects, planned interface,
conditional changes, charges, and destructive IDs. Refresh the preview if
material state changes. Resolve uncertain writes with authoritative readback
before more changes on that target.

Verify parent and repository effects. Security configurations require
successful attachment. Report ruleset migrations and deletions by ID and
verify zero local rulesets per target when required. Keep unresolved writes
and unsupported controls visible.

## Provider References

[Organizations](https://docs.github.com/en/rest/orgs/orgs) ·
[Repositories](https://docs.github.com/en/rest/repos/repos) ·
[Rulesets](https://docs.github.com/en/rest/repos/rules) ·
[Security configurations](https://docs.github.com/en/rest/code-security/configurations) ·
[Actions permissions](https://docs.github.com/en/rest/actions/permissions) ·
[GraphQL](https://docs.github.com/en/graphql/reference)
