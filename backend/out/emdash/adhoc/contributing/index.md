---
title: Contributing to EmDash | EmDash
source_url: https://docs.emdashcms.com/contributing
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.259131Z'
content_hash: b78dab11cb3b64d0e0dd2e0dde7297e97d3925a5f1e8c8ce871258170aedd002
breadcrumbs: []
parent: null
order: 8
license: null
---

# Contributing to EmDash <a id="_top"></a>

EmDash is a pnpm monorepo. The main package is `packages/core`, published as `emdash`; it contains the Astro integration, REST API, database layer, schema management, and plugin system. The React admin UI lives in `packages/admin`.
This page gives you the quickest path to a working development environment. [`CONTRIBUTING.md`](https://github.com/emdash-cms/emdash/blob/main/CONTRIBUTING.md) is the canonical source for prerequisites, repository layout, contribution policy, required checks, changesets, and pull request requirements.
## Local setup <a id="local-setup"></a>
[Section titled “Local setup”](#local-setup)

1. **Clone, install, and build the workspace.**

*Terminal window*

```bash
git clone https://github.com/emdash-cms/emdash.gitcd emdashpnpm installpnpm build
```
2. **Start the primary development demo.**

The demo runs on Node.js with SQLite at `http://localhost:4321`. On the first request, it applies the schema from `seed/seed.json`; the development bypass in the next step also adds its sample content.

*Terminal window*

```bash
cd demos/simplepnpm dev
```
3. **Open the admin panel.**
For the fastest local setup, open [the development bypass](http://localhost:4321/_emdash/api/setup/dev-bypass?redirect=/_emdash/admin). It runs migrations, creates a development administrator, signs you in, and redirects to the admin panel.
To test the passkey setup flow instead, open [the admin panel](http://localhost:4321/_emdash/admin). The setup wizard creates the database, runs migrations, and prompts you to create an administrator account.

## Development workflow <a id="development-workflow"></a>
[Section titled “Development workflow”](#development-workflow)

### Watch mode <a id="watch-mode"></a>
[Section titled “Watch mode”](#watch-mode)

When you change `packages/core` while running the demo, use two terminals so the package rebuilds automatically:
*Terminal window*

```bash
# Terminal 1 — rebuild packages/core on changecd packages/core && pnpm dev
# Terminal 2 — run the democd demos/simple && pnpm dev
```

### Checks <a id="checks"></a>
[Section titled “Checks”](#checks)

Run the required checks from the repository root before you commit:
*Terminal window*

```bash
pnpm typecheck    # TypeScriptpnpm lint         # full type-aware lintpnpm format       # auto-format with oxfmt and Prettier
```

### Tests <a id="tests"></a>
[Section titled “Tests”](#tests)

- [All tests](#tab-panel-0-0)
- [Core only](#tab-panel-0-1)
- [Watch mode](#tab-panel-0-2)
- [E2E](#tab-panel-0-3)

*Terminal window*

```bash
pnpm test
```

*Terminal window*

```bash
cd packages/core && pnpm test
```

*Terminal window*

```bash
cd packages/core && pnpm test --watch
```

*Terminal window*

```bash
pnpm test:e2e    # starts its own server
```

Tests use real in-memory SQLite databases instead of database mocks. Each test gets a fresh database.
## Choose a contribution path <a id="choose-a-contribution-path"></a>
[Section titled “Choose a contribution path”](#choose-a-contribution-path)

Bug fixes, documentation, tests, translations, chores, and behavior-preserving refactors or performance changes can go directly to an implementation pull request. A feature needs an accepted [feature plan or RFC](https://github.com/emdash-cms/emdash/tree/main/proposals) before implementation. Read the full [contribution policy](https://github.com/emdash-cms/emdash/blob/main/CONTRIBUTING.md#contribution-policy) before starting work so you know which path applies.
[`CONTRIBUTING.md`](https://github.com/emdash-cms/emdash/blob/main/CONTRIBUTING.md#project-processes) also links the canonical governance, roadmap, triage, review, proposal, and AI policies.
Documentation changes must also follow the [documentation style guide](/contributing/docs-style-guide/).
For the main execution paths through EmDash, read [Architecture (internals)](/contributing/architecture/). Code-level patterns and invariants are documented in [`AGENTS.md`](https://github.com/emdash-cms/emdash/blob/main/AGENTS.md).