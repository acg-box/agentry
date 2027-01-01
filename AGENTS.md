# Agentry

Keep the main checkout on `main` and make changes in a separate worktree.
Publishing, installation, pushes, and releases require user authorization.

Each `plugins/<name>/` directory is the installable plugin. Keep tests and
maintainer tools in `dev/`. The marketplace in `.agents/plugins/marketplace.json`
points to each plugin, and all manifests share `VERSION`.

Skills describe the goal, decisions, team constraints, and evidence of success.
Leave routine methods to the agent. Specify an order only when it protects
safety or correctness. Link to the owning rule instead of copying it.

Use the Plugin Creator and Skill Creator workflows for plugin changes.
Validate with `cargo make check` and both creators' validators.

## Project knowledge

- Use the [quickstart](openwiki/quickstart.md) to find the page for your task.
- For installation or validation, follow [operations](openwiki/operations/validation.md).
- Keep recurring rules here. Record settled decisions and their reasons in the
  relevant OpenWiki page when they change. Distinguish plans from verified behavior.
- After the code and tests settle, use `$openwiki` in this session to update
  affected pages before delivery. Verify the cited source and tests. Skip
  unchanged content. Report incomplete updates.
- Sunday maintenance uses Codex to check for omissions. Keep wiki work out
  of GitHub Actions and PR checks.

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
