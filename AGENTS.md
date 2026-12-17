# AGENTS

## Repository

This repository publishes ACG Box engineering standards as small Codex plugins.
Use [OpenWiki quickstart](openwiki/quickstart.md) for repository navigation. Read
the owning skill and relevant canonical sections when changing runtime guidance.

## Authority

- `plugins/` contains installable runtime guidance.
- `.agents/plugins/marketplace.json` contains the marketplace entry.
- `VERSION` and each plugin manifest must use the same release version.
- `openwiki/` contains repository context and maintainer operations. It does not
  replace plugin runtime authority.
- Add `dev/` only when a real test, benchmark, evaluation, fixture, or maintainer
  reference needs an owner.
- Do not add `apps/` or `packages/` until this repository owns an application or
  reusable software package.

## Work

- Keep the primary worktree on `main`. Make changes in a separate worktree.
- Use the plugin and skill creation workflows for manifests, marketplace entries,
  skills, and `agents/openai.yaml`.
- Keep one canonical standard. Link to it instead of copying its rules into
  OpenWiki or the README.
- Skills supply team policy, non-obvious constraints, and completion criteria.
  Leave general implementation, troubleshooting, and test selection to the model.
- Run `cargo make check`, the Plugin Creator validator, and the Skill Creator
  validator before a ready claim.
- For durable workflow or layout changes, update source authority first. Then run
  `openwiki code --update --print` and review all proposed OpenWiki and `AGENTS.md`
  changes. Curate directly when generation cannot preserve the repository's small
  ownership model.
- Do not install, publish, push, or release unless the user requests it.

<!-- OPENWIKI:START -->

## OpenWiki

This repository has a generated `openwiki/` evidence index. It is optional just-in-time context, not required startup reading.

- Do not enumerate, preload, or search wikis at task start. Use retrieval when the user asks for it, when unfamiliar architecture or dependency behavior materially affects the task, or when source inspection leaves an important uncertainty. Stop once the question is grounded.
- When those conditions apply and OpenWiki retrieval tools are available, use `openwiki_search` for just-in-time context and `openwiki_read` for the relevant complete sections. If search returns `workspace_required`, ask which listed workspace to use and retry with its ID.
- Use `openwiki_list_workspaces` or `openwiki_list_wikis` when workspace membership itself needs to be discovered.
- If the retrieval tools are unavailable, read `openwiki/quickstart.md` and follow its links to the relevant pages.
- Treat source code and tests as authoritative. A brief's unknowns and review items are verification gaps, not automatic requirements.
- Prefer the narrowest quiet validation that proves the changed behavior. Preserve complete failure output.

Use the repository's documented maintenance process to refresh generated pages after source changes. Check its configuration and completed runs before relying on automatic updates. Do not hand-edit generated OpenWiki pages unless explicitly asked; prefer updating source code/docs and letting OpenWiki regenerate.

<!-- OPENWIKI:END -->
