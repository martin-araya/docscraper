---
title: CLI Reference | EmDash
source_url: https://docs.emdashcms.com/reference/cli
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.662938Z'
content_hash: a0413923f252e9fa73b50b78ce0cb1a6ac6693d07508018e861b32c168ddfefa
breadcrumbs: []
parent: null
order: 82
license: null
---

# CLI Reference <a id="_top"></a>

The EmDash CLI provides commands for database setup, type generation, creating and editing content, schema management, media, and site export and import.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

The CLI is included with the `emdash` package. Install it with the following command:
*Terminal window*

```bash
npm install emdash
```

Run commands with `` npx emdash `` or add scripts to `package.json`. The binary is also available as `em` for brevity.
Start your site with its package script, such as `` pnpm dev ``. The package script starts Astro; the EmDash integration generates `emdash-env.d.ts`, while the runtime runs pending migrations on the first request and, before setup is completed, applies the bundled seed’s schema and structure once. Sample content from the seed is applied only when an administrator chooses it in the setup wizard.
## Authentication <a id="authentication"></a>
[Section titled “Authentication”](#authentication)

Commands that connect to a running EmDash instance resolve authentication in this order:
1. **`--token` flag** — explicit token on the command line
2. **`EMDASH_TOKEN` env var**
3. **Stored credentials** from `~/.config/emdash/auth.json` (saved by `` emdash login ``)
4. **Dev bypass** — if the URL is localhost and no token is available, automatically authenticates via the dev bypass endpoint after setup is complete

The `types`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, and `site` commands connect to a running instance. Authentication commands have their own connection options. When targeting a local development server, no token is needed.
The local development bypass requires setup to be complete. In passkey mode, it also requires an existing user. Before setup is complete, it creates no account or session and returns `` 409 SETUP_REQUIRED ``. Finish the wizard at `/_emdash/admin/setup`, or explicitly skip it under `` astro dev `` with `/_emdash/api/setup/dev-bypass?content=0`. Skipping applies the schema and structure but does not add sample entries, bylines, or taxonomy terms.
If the setup wizard is blocked by `` Admin user already exists `` because an earlier dev bypass created `dev@emdash.local`, open `/_emdash/api/setup/dev-bypass?content=0` under `` astro dev ``. This reuses the existing dev account and completes setup; it does not replace the dev account with a personal account.
## Common flags <a id="common-flags"></a>
[Section titled “Common flags”](#common-flags)

Connection flags vary by command. The grouped commands below mean every subcommand in that group.
```mermaid
block-beta
columns 4
  h_0["<b>Flag</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Available on</b>"]
  h_3["<b>Description and default</b>"]
  c_0_0["`--url`"]
  c_0_1["`-u`"]
  c_0_2["`types`, `login`, `logout`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site`"]
  c_0_3["Instance URL; defaults to `EMDASH_URL` or `http://localhost:4321`"]
  c_1_0["`--token`"]
  c_1_1["`-t`"]
  c_1_2["`types`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site`"]
  c_1_3["Token from the flag, `EMDASH_TOKEN`, or stored credentials"]
  c_2_0["`` --header 'Name: Value' ``"]
  c_2_1["`-H`"]
  c_2_2["`types`, `login`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site`"]
  c_2_3["Repeatable header merged with `EMDASH_HEADERS` and stored headers"]
  c_3_0["`--json`"]
  c_3_1["-"]
  c_3_2["`whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site`"]
  c_3_3["Write raw JSON instead of terminal-formatted output"]
```

| Flag | Alias | Available on | Description and default |
|---|---|---|---|
| `--url` | `-u` | `types`, `login`, `logout`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site` | Instance URL; defaults to `EMDASH_URL` or `http://localhost:4321` |
| `--token` | `-t` | `types`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site` | Token from the flag, `EMDASH_TOKEN`, or stored credentials |
| `` --header "Name: Value" `` | `-H` | `types`, `login`, `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site` | Repeatable header merged with `EMDASH_HEADERS` and stored headers |
| `--json` |  | `whoami`, `content`, `schema`, `media`, `search`, `taxonomy`, `menu`, `site` | Write raw JSON instead of terminal-formatted output |


## Output <a id="output"></a>
[Section titled “Output”](#output)

When a command writes results to an interactive terminal, it formats them for reading. The commands listed with `--json` above write raw JSON when the flag is set or their output is piped. `` emdash migrate `` emits JSON only with its explicit `--json` option.
## Commands <a id="commands"></a>
[Section titled “Commands”](#commands)

### `` emdash init `` <a id="emdash-init"></a>
[Section titled “emdash init”](#emdash-init)

Initialize a local SQLite database from the template metadata in `package.json`. The command runs core migrations, then applies the optional SQL file named by `emdash.schema`. Run `` emdash seed `` separately for JSON seed data.
*Terminal window*

```bash
npx emdash init [options]
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--database`"]
  c_0_1["`-d`"]
  c_0_2["SQLite database path"]
  c_0_3["`./data.db`"]
  c_1_0["`--cwd`"]
  c_1_1["-"]
  c_1_2["Project working directory"]
  c_1_3["Current directory"]
  c_2_0["`--force`"]
  c_2_1["`-f`"]
  c_2_2["Reapply the template schema when collections already exist"]
  c_2_3["`false`"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--database` | `-d` | SQLite database path | `./data.db` |
| `--cwd` |  | Project working directory | Current directory |
| `--force` | `-f` | Reapply the template schema when collections already exist | `false` |


Without `--force`, an initialized database is left unchanged. This command opens a local SQLite file directly; use `` emdash migrate `` for deployment-managed D1, PostgreSQL, libSQL, or Hyperdrive migrations.
### `` emdash doctor `` <a id="emdash-doctor"></a>
[Section titled “emdash doctor”](#emdash-doctor)

Check a local SQLite database for connection, migration, collection, table, and user problems. If the project has a Wrangler configuration, the command also checks that a Cron Trigger and EmDash `scheduled()` handler are configured together.
*Terminal window*

```bash
npx emdash doctor [options]
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--database`"]
  c_0_1["`-d`"]
  c_0_2["SQLite database path"]
  c_0_3["`./data.db`"]
  c_1_0["`--cwd`"]
  c_1_1["-"]
  c_1_2["Project working directory"]
  c_1_3["Current directory"]
  c_2_0["`--json`"]
  c_2_1["-"]
  c_2_2["Emit structured results"]
  c_2_3["`false`"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--database` | `-d` | SQLite database path | `./data.db` |
| `--cwd` |  | Project working directory | Current directory |
| `--json` |  | Emit structured results | `false` |


The command reports each check as pass, warning, or failure and exits non-zero when a check fails.
### `` emdash seed `` <a id="emdash-seed"></a>
[Section titled “emdash seed”](#emdash-seed)

Validate or apply a JSON seed to a local SQLite database. The command uses the positional path when provided, then `.emdash/seed.json`, then the `emdash.seed` path from `package.json`.
*Terminal window*

```bash
npx emdash seed [path] [options]
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--database`"]
  c_0_1["`-d`"]
  c_0_2["SQLite database path"]
  c_0_3["`./data.db`"]
  c_1_0["`--cwd`"]
  c_1_1["-"]
  c_1_2["Project working directory"]
  c_1_3["Current directory"]
  c_2_0["`--validate`"]
  c_2_1["-"]
  c_2_2["Validate the seed without changing the database"]
  c_2_3["`false`"]
  c_3_0["`--no-content`"]
  c_3_1["-"]
  c_3_2["Skip entries, bylines, and taxonomy terms"]
  c_3_3["`false`"]
  c_4_0["`--on-conflict`"]
  c_4_1["-"]
  c_4_2["Handle existing records with `skip`, `update`, or `error`"]
  c_4_3["`skip`"]
  c_5_0["`--uploads-dir`"]
  c_5_1["-"]
  c_5_2["Local directory used for seed media"]
  c_5_3["`./uploads`"]
  c_6_0["`--media-base-url`"]
  c_6_1["-"]
  c_6_2["Base URL stored for local seed media"]
  c_6_3["`/_emdash/api/media/file`"]
  c_7_0["`--skip-media`"]
  c_7_1["-"]
  c_7_2["Keep `$media` URLs as external references; skip local files and leave their fields unset"]
  c_7_3["`false`"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--database` | `-d` | SQLite database path | `./data.db` |
| `--cwd` |  | Project working directory | Current directory |
| `--validate` |  | Validate the seed without changing the database | `false` |
| `--no-content` |  | Skip entries, bylines, and taxonomy terms | `false` |
| `--on-conflict` |  | Handle existing records with `skip`, `update`, or `error` | `skip` |
| `--uploads-dir` |  | Local directory used for seed media | `./uploads` |
| `--media-base-url` |  | Base URL stored for local seed media | `/_emdash/api/media/file` |
| `--skip-media` |  | Keep `$media` URLs as external references; skip local files and leave their fields unset | `false` |


Applying a seed runs core migrations first. Use `--validate` in continuous integration when you need to check the file without opening or creating the database.
### `` emdash migrate `` <a id="emdash-migrate"></a>
[Section titled “emdash migrate”](#emdash-migrate)

Check or apply the core migration set emitted by an Astro build.
*Terminal window*

```bash
npx emdash migrate [options]npx emdash migrate --check [options]npx emdash migrate --status --json [options]npx emdash migrate --release-lock <id> [options]npx emdash migrate --take-over-lock <id> [options]
```

By default the command discovers the project root and reads `.emdash/migrations.json`. It validates the manifest against the project’s installed EmDash package, resolves the adapter’s project-local executor, and prints the immutable target before any SQL.
#### Options <a id="options"></a>
[Section titled “Options”](#options)

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--check`"]
  c_0_1["Apply nothing; exit non-zero for pending or unknown migration records"]
  c_1_0["`--status`"]
  c_1_1["Report exact status without applying; exit zero after a successful report"]
  c_2_0["`--json`"]
  c_2_1["Emit the stable migration report as JSON"]
  c_3_0["`` --manifest ``"]
  c_3_1["Read a non-standard manifest path"]
  c_4_0["`--from-config`"]
  c_4_1["Explicitly evaluate trusted Astro configuration instead of a manifest"]
  c_5_0["`` --config ``"]
  c_5_1["Astro config path used with `--from-config`"]
  c_6_0["`` --expected-target-fingerprint ``"]
  c_6_1["Required guard for non-interactive apply, lock release, or lock take-over"]
  c_7_0["`` --release-lock ``"]
  c_7_1["Release the D1 migration lock with the id that `--status` reports; cannot be combined with `--check` or `--status`"]
  c_8_0["`` --take-over-lock ``"]
  c_8_1["Apply pending migrations under the D1 migration lock with the id that `--status` reports, without freeing it in betwe..."]
  c_9_0["`` --database ``"]
  c_9_1["Override a SQLite path"]
  c_10_0["`` --database-url-env ``"]
  c_10_1["Override a PostgreSQL connection-variable name"]
  c_11_0["`` --d1 ``"]
  c_11_1["Select a D1 database explicitly"]
  c_12_0["`` --account-id ``"]
  c_12_1["Select a Cloudflare account explicitly"]
  c_13_0["`` --wrangler-config ``"]
  c_13_1["Read D1 binding metadata from an explicit Wrangler config"]
  c_14_0["`` --wrangler-env ``"]
  c_14_1["Select an environment; requires `--wrangler-config`"]
```

| Option | Description |
|---|---|
| `--check` | Apply nothing; exit non-zero for pending or unknown migration records |
| `--status` | Report exact status without applying; exit zero after a successful report |
| `--json` | Emit the stable migration report as JSON |
| `` --manifest <path> `` | Read a non-standard manifest path |
| `--from-config` | Explicitly evaluate trusted Astro configuration instead of a manifest |
| `` --config <path> `` | Astro config path used with `--from-config` |
| `` --expected-target-fingerprint <sha256> `` | Required guard for non-interactive apply, lock release, or lock take-over |
| `` --release-lock <id> `` | Release the D1 migration lock with the id that `--status` reports; cannot be combined with `--check` or `--status` |
| `` --take-over-lock <id> `` | Apply pending migrations under the D1 migration lock with the id that `--status` reports, without freeing it in between; cannot be combined with `--check`, `--status`, or `--release-lock` |
| `` --database <path> `` | Override a SQLite path |
| `` --database-url-env <name> `` | Override a PostgreSQL connection-variable name |
| `` --d1 <uuid-or-name> `` | Select a D1 database explicitly |
| `` --account-id <id> `` | Select a Cloudflare account explicitly |
| `` --wrangler-config <path> `` | Read D1 binding metadata from an explicit Wrangler config |
| `` --wrangler-env <name> `` | Select an environment; requires `--wrangler-config` |


Interactive human-readable apply, lock release, and lock take-over ask for confirmation. Non-interactive apply, lock release, or lock take-over, and every one of them using `--json`, require the exact fingerprint printed for the target. There is no `down` or `--dry-run`; use `--check` to determine whether work is required.
#### Exit codes <a id="exit-codes"></a>
[Section titled “Exit codes”](#exit-codes)

```mermaid
block-beta
columns 2
  h_0["<b>Code</b>"]
  h_1["<b>Meaning</b>"]
  c_0_0["`0`"]
  c_0_1["Success, including a successful `--status` report"]
  c_1_0["`1`"]
  c_1_1["Validation, configuration, target, migration, or cleanup error"]
  c_2_0["`2`"]
  c_2_1["`--check` found pending known migrations"]
  c_3_0["`3`"]
  c_3_1["`--check` found unknown applied records (takes precedence over pending)"]
  c_4_0["`4`"]
  c_4_1["Confirmation missing, declined, or target fingerprint mismatch"]
  c_5_0["`130`"]
  c_5_1["Interrupted after bounded executor cleanup"]
```

| Code | Meaning |
|---|---|
| `0` | Success, including a successful `--status` report |
| `1` | Validation, configuration, target, migration, or cleanup error |
| `2` | `--check` found pending known migrations |
| `3` | `--check` found unknown applied records (takes precedence over pending) |
| `4` | Confirmation missing, declined, or target fingerprint mismatch |
| `130` | Interrupted after bounded executor cleanup |


See [Manage Core Database Migrations](/deployment/core-migrations/) for deployment order, target credentials, and the D1 migration lock.
### `` emdash types `` <a id="emdash-types"></a>
[Section titled “emdash types”](#emdash-types)

Generate TypeScript types from a running EmDash instance’s schema.
*Terminal window*

```bash
npx emdash types [options]
```

#### Options <a id="options-1"></a>
[Section titled “Options”](#options-1)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--url`"]
  c_0_1["`-u`"]
  c_0_2["EmDash instance URL"]
  c_0_3["`EMDASH_URL` or `http://localhost:4321`"]
  c_1_0["`--token`"]
  c_1_1["`-t`"]
  c_1_2["Auth token"]
  c_1_3["From env or stored credentials"]
  c_2_0["`--header`"]
  c_2_1["`-H`"]
  c_2_2["Custom request header; repeatable"]
  c_2_3["From env or stored credentials"]
  c_3_0["`--json`"]
  c_3_1["-"]
  c_3_2["Accepted but does not change this command’s files or progress output"]
  c_3_3["—"]
  c_4_0["`--output`"]
  c_4_1["`-o`"]
  c_4_2["Output path for types"]
  c_4_3["`.emdash/types.ts`"]
  c_5_0["`--cwd`"]
  c_5_1["-"]
  c_5_2["Working directory"]
  c_5_3["Current directory"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--url` | `-u` | EmDash instance URL | `EMDASH_URL` or `http://localhost:4321` |
| `--token` | `-t` | Auth token | From env or stored credentials |
| `--header` | `-H` | Custom request header; repeatable | From env or stored credentials |
| `--json` |  | Accepted but does not change this command’s files or progress output | — |
| `--output` | `-o` | Output path for types | `.emdash/types.ts` |
| `--cwd` |  | Working directory | Current directory |


#### Examples <a id="examples"></a>
[Section titled “Examples”](#examples)

*Terminal window*

```bash
# Generate types from local dev servernpx emdash types
# Generate from remote instancenpx emdash types --url https://example.com
# Custom output pathnpx emdash types --output src/types/emdash.ts
```

#### Behavior <a id="behavior"></a>
[Section titled “Behavior”](#behavior)

1. Fetches the schema from the instance
2. Generates TypeScript type definitions
3. Writes types to the output file
4. Writes `schema.json` alongside for reference

### `` emdash login `` <a id="emdash-login"></a>
[Section titled “emdash login”](#emdash-login)

Log in to an EmDash instance using OAuth Device Flow.
*Terminal window*

```bash
npx emdash login [options]
```

#### Options <a id="options-2"></a>
[Section titled “Options”](#options-2)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--url`"]
  c_0_1["`-u`"]
  c_0_2["EmDash instance URL"]
  c_0_3["`EMDASH_URL` or `http://localhost:4321`"]
  c_1_0["`--header`"]
  c_1_1["`-H`"]
  c_1_2["Custom request header; repeatable"]
  c_1_3["From `EMDASH_HEADERS`"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--url` | `-u` | EmDash instance URL | `EMDASH_URL` or `http://localhost:4321` |
| `--header` | `-H` | Custom request header; repeatable | From `EMDASH_HEADERS` |


#### Behavior <a id="behavior-1"></a>
[Section titled “Behavior”](#behavior-1)

1. Discovers auth endpoints from the instance
2. If localhost and no auth configured, uses dev bypass automatically
3. Otherwise initiates OAuth Device Flow — displays a code and opens your browser. After you enter the code, the admin page lists the permissions the CLI will receive, and any requested permissions your role does not allow, before you approve.
4. Polls for authorization, then saves credentials to `~/.config/emdash/auth.json`

Saved credentials are used automatically by all subsequent commands targeting the same instance.
### `` emdash logout `` <a id="emdash-logout"></a>
[Section titled “emdash logout”](#emdash-logout)

Log out and remove stored credentials.
*Terminal window*

```bash
npx emdash logout [options]
```

#### Options <a id="options-3"></a>
[Section titled “Options”](#options-3)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--url`"]
  c_0_1["`-u`"]
  c_0_2["EmDash instance URL"]
  c_0_3["`EMDASH_URL` or `http://localhost:4321`"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--url` | `-u` | EmDash instance URL | `EMDASH_URL` or `http://localhost:4321` |


### `` emdash whoami `` <a id="emdash-whoami"></a>
[Section titled “emdash whoami”](#emdash-whoami)

Show the current authenticated user.
*Terminal window*

```bash
npx emdash whoami [options]
```

#### Options <a id="options-4"></a>
[Section titled “Options”](#options-4)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--url`"]
  c_0_1["`-u`"]
  c_0_2["EmDash instance URL"]
  c_0_3["`EMDASH_URL` or `http://localhost:4321`"]
  c_1_0["`--token`"]
  c_1_1["`-t`"]
  c_1_2["Auth token"]
  c_1_3["From env/stored creds"]
  c_2_0["`` --header 'Name: Value' ``"]
  c_2_1["`-H`"]
  c_2_2["Custom header, repeatable"]
  c_2_3["Merged with `EMDASH_HEADERS`"]
  c_3_0["`--json`"]
  c_3_1["-"]
  c_3_2["Output as JSON"]
  c_3_3["-"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--url` | `-u` | EmDash instance URL | `EMDASH_URL` or `http://localhost:4321` |
| `--token` | `-t` | Auth token | From env/stored creds |
| `` --header "Name: Value" `` | `-H` | Custom header, repeatable | Merged with `EMDASH_HEADERS` |
| `--json` |  | Output as JSON |  |


Displays email, name, role, auth method, and instance URL. On localhost with no token or stored credentials, `whoami` signs in through the dev bypass after setup is complete. It creates `dev@emdash.local` if needed and reports that user. Before setup is complete, `whoami` exits with status `1` and prints setup guidance. See [Authentication](#authentication) for setup prerequisites, the wizard and explicit setup-bypass paths, and recovery advice.
It also exits with a non-zero status when the instance can’t be reached or the dev bypass is unavailable, for example when the site isn’t running under `` astro dev ``.
### `` emdash content `` <a id="emdash-content"></a>
[Section titled “emdash content”](#emdash-content)

Manage content items. All subcommands use the remote API via `EmDashClient`.
#### `` content list <collection> `` <a id="content-list-collection"></a>
[Section titled “content list \<collection\>”](#content-list-collection)

*Terminal window*

```bash
npx emdash content list postsnpx emdash content list posts --status published --limit 10
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--status`"]
  c_0_1["Filter by status"]
  c_1_0["`--locale`"]
  c_1_1["Filter by locale"]
  c_2_0["`--limit`"]
  c_2_1["Maximum items"]
  c_3_0["`--cursor`"]
  c_3_1["Pagination cursor"]
```

| Option | Description |
|---|---|
| `--status` | Filter by status |
| `--locale` | Filter by locale |
| `--limit` | Maximum items |
| `--cursor` | Pagination cursor |


#### `` content get <collection> <id> `` <a id="content-get-collection-id"></a>
[Section titled “content get \<collection\> \<id\>”](#content-get-collection-id)

*Terminal window*

```bash
npx emdash content get posts 01ABC123npx emdash content get posts 01ABC123 --raw
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--locale`"]
  c_0_1["Locale to use when the ID argument is a slug"]
  c_1_0["`--raw`"]
  c_1_1["Return raw Portable Text instead of Markdown"]
  c_2_0["`--published`"]
  c_2_1["Ignore a pending draft and return published data only"]
```

| Option | Description |
|---|---|
| `--locale` | Locale to use when the ID argument is a slug |
| `--raw` | Return raw Portable Text instead of Markdown |
| `--published` | Ignore a pending draft and return published data only |


The response includes a `_rev` token. Pass it to `` content update `` to confirm you have seen the current state before overwriting it.
#### `` content create <collection> `` <a id="content-create-collection"></a>
[Section titled “content create \<collection\>”](#content-create-collection)

*Terminal window*

```bash
npx emdash content create posts --data '{"title": "Hello"}'npx emdash content create posts --file post.json --slug hello-worldcat post.json | npx emdash content create posts --stdin
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--data`"]
  c_0_1["JSON string with content data"]
  c_1_0["`--file`"]
  c_1_1["Read data from a JSON file"]
  c_2_0["`--stdin`"]
  c_2_1["Read data from stdin"]
  c_3_0["`--slug`"]
  c_3_1["Content slug"]
  c_4_0["`--locale`"]
  c_4_1["Content locale"]
  c_5_0["`--translation-of`"]
  c_5_1["ID of a content item to link this as a translation of"]
  c_6_0["`--draft`"]
  c_6_1["Keep as draft instead of auto-publishing"]
```

| Option | Description |
|---|---|
| `--data` | JSON string with content data |
| `--file` | Read data from a JSON file |
| `--stdin` | Read data from stdin |
| `--slug` | Content slug |
| `--locale` | Content locale |
| `--translation-of` | ID of a content item to link this as a translation of |
| `--draft` | Keep as draft instead of auto-publishing |


Provide data via exactly one of `--data`, `--file`, or `--stdin`. New items are auto-published unless `--draft` is set.
#### `` content update <collection> <id> `` <a id="content-update-collection-id"></a>
[Section titled “content update \<collection\> \<id\>”](#content-update-collection-id)

You must provide the `_rev` token from a prior `get` to prove you have seen the current state. This prevents overwriting changes you have not seen. The following steps read an item, then update it with that token:
*Terminal window*

```bash
# 1. Read the item, note the _revnpx emdash content get posts 01ABC123
# 2. Update with the _rev from step 1npx emdash content update posts 01ABC123 \  --rev MToyMDI2LTAyLTE0... \  --data '{"title": "Updated"}'
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--rev`"]
  c_0_1["Revision token from `get` (required)"]
  c_1_0["`--data`"]
  c_1_1["JSON string with content data"]
  c_2_0["`--file`"]
  c_2_1["Read data from a JSON file"]
  c_3_0["`--locale`"]
  c_3_1["Locale to use when the ID argument is a slug"]
  c_4_0["`--draft`"]
  c_4_1["Keep the update as a draft instead of auto-publishing"]
  c_5_0["`--override-lock`"]
  c_5_1["Write even though another editor has the entry open"]
```

| Option | Description |
|---|---|
| `--rev` | Revision token from `get` (required) |
| `--data` | JSON string with content data |
| `--file` | Read data from a JSON file |
| `--locale` | Locale to use when the ID argument is a slug |
| `--draft` | Keep the update as a draft instead of auto-publishing |
| `--override-lock` | Write even though another editor has the entry open |


If the item has changed since your `get`, the server returns 409 Conflict — re-read and try again.
If someone has the entry open in the admin, the server returns 409 with code
`ENTRY_LOCKED` and a message that names the holder. Wait for them to finish, or
pass `--override-lock`. The same flag is available on `` content delete ``,
`` content publish ``, `` content unpublish `` and `` content schedule ``.
`` content delete ``, `` content publish ``, `` content unpublish ``, `` content schedule ``
and `` content restore `` also accept `--locale`. When the ID argument is a slug
that exists in more than one locale, these commands and `` content update `` fail
with `AMBIGUOUS_LOCALE` until you pass `--locale` or use the entry’s ID.
`` content get `` without `--locale` returns the default locale’s entry, or the
entry with the lowest locale code when the default locale has none.
#### `` content delete <collection> <id> `` <a id="content-delete-collection-id"></a>
[Section titled “content delete \<collection\> \<id\>”](#content-delete-collection-id)

*Terminal window*

```bash
npx emdash content delete posts 01ABC123
```

Soft-deletes the content item (moves to trash).
Pass `--override-lock` to delete an entry that another editor has open.
Pass `--locale` to choose the entry when the ID argument is a slug that exists in more than one locale.
#### `` content publish <collection> <id> `` <a id="content-publish-collection-id"></a>
[Section titled “content publish \<collection\> \<id\>”](#content-publish-collection-id)

*Terminal window*

```bash
npx emdash content publish posts 01ABC123
```

Pass `--override-lock` to publish an entry that another editor has open.
Pass `--locale` to choose the entry when the ID argument is a slug that exists in more than one locale.
#### `` content unpublish <collection> <id> `` <a id="content-unpublish-collection-id"></a>
[Section titled “content unpublish \<collection\> \<id\>”](#content-unpublish-collection-id)

*Terminal window*

```bash
npx emdash content unpublish posts 01ABC123
```

Pass `--override-lock` to unpublish an entry that another editor has open.
Pass `--locale` to choose the entry when the ID argument is a slug that exists in more than one locale.
#### `` content schedule <collection> <id> `` <a id="content-schedule-collection-id"></a>
[Section titled “content schedule \<collection\> \<id\>”](#content-schedule-collection-id)

*Terminal window*

```bash
npx emdash content schedule posts 01ABC123 --at 2026-03-01T09:00:00Z
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--at`"]
  c_0_1["ISO 8601 datetime with `Z` or an explicit UTC offset (required)"]
```

| Option | Description |
|---|---|
| `--at` | ISO 8601 datetime with `Z` or an explicit UTC offset (required) |


Pass `--override-lock` to schedule an entry that another editor has open.
Pass `--locale` to choose the entry when the ID argument is a slug that exists in more than one locale.
#### `` content restore <collection> <id> `` <a id="content-restore-collection-id"></a>
[Section titled “content restore \<collection\> \<id\>”](#content-restore-collection-id)

*Terminal window*

```bash
npx emdash content restore posts 01ABC123
```

Restores a trashed content item.
Pass `--locale` to choose the entry when the ID argument is a slug that exists in more than one locale.
#### `` content translations <collection> <id> `` <a id="content-translations-collection-id"></a>
[Section titled “content translations \<collection\> \<id\>”](#content-translations-collection-id)

List every translation in the entry’s translation group:
*Terminal window*

```bash
npx emdash content translations posts 01ABC123
```

The result includes each translation’s ID, locale, slug, status, and whether it is the requested entry.
### `` emdash schema `` <a id="emdash-schema"></a>
[Section titled “emdash schema”](#emdash-schema)

Manage collections and fields.
#### `` schema list `` <a id="schema-list"></a>
[Section titled “schema list”](#schema-list)

*Terminal window*

```bash
npx emdash schema list
```

Lists all collections.
#### `` schema get <collection> `` <a id="schema-get-collection"></a>
[Section titled “schema get \<collection\>”](#schema-get-collection)

*Terminal window*

```bash
npx emdash schema get posts
```

Shows a collection with all its fields.
#### `` schema create <collection> `` <a id="schema-create-collection"></a>
[Section titled “schema create \<collection\>”](#schema-create-collection)

*Terminal window*

```bash
npx emdash schema create articles --label Articlesnpx emdash schema create articles --label Articles --label-singular Article --description "Blog articles"
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--label`"]
  c_0_1["Collection label (required)"]
  c_1_0["`--label-singular`"]
  c_1_1["Singular label"]
  c_2_0["`--description`"]
  c_2_1["Collection description"]
```

| Option | Description |
|---|---|
| `--label` | Collection label (required) |
| `--label-singular` | Singular label |
| `--description` | Collection description |


#### `` schema delete <collection> `` <a id="schema-delete-collection"></a>
[Section titled “schema delete \<collection\>”](#schema-delete-collection)

*Terminal window*

```bash
npx emdash schema delete articlesnpx emdash schema delete articles --force
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--force`"]
  c_0_1["Skip confirmation"]
```

| Option | Description |
|---|---|
| `--force` | Skip confirmation |


Prompts for confirmation unless `--force` is set.
#### `` schema add-field <collection> <field> `` <a id="schema-add-field-collection-field"></a>
[Section titled “schema add-field \<collection\> \<field\>”](#schema-add-field-collection-field)

*Terminal window*

```bash
npx emdash schema add-field posts body --type portableText --label "Body Content"npx emdash schema add-field posts featured --type boolean --required
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--type`"]
  c_0_1["Field type: string, text, url, number, integer, boolean, datetime, select, multiSelect, portableText, image, file, re..."]
  c_1_0["`--label`"]
  c_1_1["Field label (defaults to field slug)"]
  c_2_0["`--required`"]
  c_2_1["Whether the field is required"]
```

| Option | Description |
|---|---|
| `--type` | Field type: string, text, url, number, integer, boolean, datetime, select, multiSelect, portableText, image, file, reference, json, slug, or repeater (required) |
| `--label` | Field label (defaults to field slug) |
| `--required` | Whether the field is required |


#### `` schema remove-field <collection> <field> `` <a id="schema-remove-field-collection-field"></a>
[Section titled “schema remove-field \<collection\> \<field\>”](#schema-remove-field-collection-field)

*Terminal window*

```bash
npx emdash schema remove-field posts featured
```

### `` emdash media `` <a id="emdash-media"></a>
[Section titled “emdash media”](#emdash-media)

Manage media items.
#### `` media list `` <a id="media-list"></a>
[Section titled “media list”](#media-list)

*Terminal window*

```bash
npx emdash media listnpx emdash media list --mime image/png --limit 20
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--mime`"]
  c_0_1["Filter by MIME type"]
  c_1_0["`--limit`"]
  c_1_1["Number of items"]
  c_2_0["`--cursor`"]
  c_2_1["Pagination cursor"]
```

| Option | Description |
|---|---|
| `--mime` | Filter by MIME type |
| `--limit` | Number of items |
| `--cursor` | Pagination cursor |


#### `` media upload <file> `` <a id="media-upload-file"></a>
[Section titled “media upload \<file\>”](#media-upload-file)

*Terminal window*

```bash
npx emdash media upload ./photo.jpgnpx emdash media upload ./photo.jpg --alt "A sunset" --caption "Taken in Bristol"
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--alt`"]
  c_0_1["Alt text"]
  c_1_0["`--caption`"]
  c_1_1["Caption text"]
```

| Option | Description |
|---|---|
| `--alt` | Alt text |
| `--caption` | Caption text |


#### `` media get <id> `` <a id="media-get-id"></a>
[Section titled “media get \<id\>”](#media-get-id)

*Terminal window*

```bash
npx emdash media get 01MEDIA123
```

#### `` media delete <id> `` <a id="media-delete-id"></a>
[Section titled “media delete \<id\>”](#media-delete-id)

*Terminal window*

```bash
npx emdash media delete 01MEDIA123
```

#### `` media repair-usage `` <a id="media-repair-usage"></a>
[Section titled “media repair-usage”](#media-repair-usage)

Repair content media usage indexes for one collection or for every content collection. Use this after imports or direct database writes when usage coverage is stale or untrusted.
*Terminal window*

```bash
npx emdash media repair-usage --collection postsnpx emdash media repair-usage --allnpx emdash media repair-usage --all --json
```

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`--collection`"]
  c_0_1["`-c`"]
  c_0_2["Repair one content collection"]
  c_1_0["`--all`"]
  c_1_1["-"]
  c_1_2["Repair every content collection"]
```

| Option | Alias | Description |
|---|---|---|
| `--collection` | `-c` | Repair one content collection |
| `--all` |  | Repair every content collection |


Pass exactly one of `--collection` or `--all`. Remote repair requires an Admin user and an auth token with the `admin` scope.
Repair runs synchronously, including with `--collection`. There are no cursor or limit options. Prefer `--collection` when you only need to repair one collection.
On D1 with Workers Paid, if repair reaches its per-request database query budget, it stops with `CONTENT_USAGE_QUERY_LIMIT` in the affected collection’s `lastErrorCode`. The result preserves the number of sources already indexed and reports `partial` (or `failed` if no progress was made), leaving queries available to release write leases and save status. This does not establish complete coverage. A single large collection can still exceed this budget; this command does not yet support resumable batches. Rerunning restarts at the first entry, so repeated runs may also be unable to finish the collection. This safeguard does not account for the lower D1 query allowance on Workers Free.
Structured `complete`, `partial`, and `stale` repair results exit `0`; structured `failed` results exit `1`. Automation and cron jobs should use `--json` and parse `status`, `failedSourceCount`, `skippedSourceCount`, and per-collection summaries instead of treating exit `0` as complete coverage.
### `` emdash search `` <a id="emdash-search"></a>
[Section titled “emdash search”](#emdash-search)

Full-text search across content.
*Terminal window*

```bash
npx emdash search "hello world"npx emdash search "hello" --collection posts --limit 5
```

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`--collection`"]
  c_0_1["`-c`"]
  c_0_2["Filter by collection"]
  c_1_0["`--locale`"]
  c_1_1["-"]
  c_1_2["Filter by locale"]
  c_2_0["`--limit`"]
  c_2_1["`-l`"]
  c_2_2["Maximum results"]
```

| Option | Alias | Description |
|---|---|---|
| `--collection` | `-c` | Filter by collection |
| `--locale` |  | Filter by locale |
| `--limit` | `-l` | Maximum results |


### `` emdash taxonomy `` <a id="emdash-taxonomy"></a>
[Section titled “emdash taxonomy”](#emdash-taxonomy)

Manage taxonomies and terms.
#### `` taxonomy list `` <a id="taxonomy-list"></a>
[Section titled “taxonomy list”](#taxonomy-list)

*Terminal window*

```bash
npx emdash taxonomy list
```

#### `` taxonomy terms <name> `` <a id="taxonomy-terms-name"></a>
[Section titled “taxonomy terms \<name\>”](#taxonomy-terms-name)

*Terminal window*

```bash
npx emdash taxonomy terms categoriesnpx emdash taxonomy terms tags --limit 50
```

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`--limit`"]
  c_0_1["`-l`"]
  c_0_2["Maximum terms"]
  c_1_0["`--cursor`"]
  c_1_1["-"]
  c_1_2["Pagination cursor"]
```

| Option | Alias | Description |
|---|---|---|
| `--limit` | `-l` | Maximum terms |
| `--cursor` |  | Pagination cursor |


#### `` taxonomy add-term <taxonomy> `` <a id="taxonomy-add-term-taxonomy"></a>
[Section titled “taxonomy add-term \<taxonomy\>”](#taxonomy-add-term-taxonomy)

*Terminal window*

```bash
npx emdash taxonomy add-term categories --name "Tech" --slug technpx emdash taxonomy add-term categories --name "Frontend" --parent 01PARENT123
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--name`"]
  c_0_1["Term label (required)"]
  c_1_0["`--slug`"]
  c_1_1["Term slug (defaults to slugified name)"]
  c_2_0["`--parent`"]
  c_2_1["Parent term ID (for hierarchical taxonomies)"]
```

| Option | Description |
|---|---|
| `--name` | Term label (required) |
| `--slug` | Term slug (defaults to slugified name) |
| `--parent` | Parent term ID (for hierarchical taxonomies) |


### `` emdash menu `` <a id="emdash-menu"></a>
[Section titled “emdash menu”](#emdash-menu)

Manage navigation menus.
#### `` menu list `` <a id="menu-list"></a>
[Section titled “menu list”](#menu-list)

*Terminal window*

```bash
npx emdash menu list
```

#### `` menu get <name> `` <a id="menu-get-name"></a>
[Section titled “menu get \<name\>”](#menu-get-name)

*Terminal window*

```bash
npx emdash menu get primary
```

Returns the menu with all its items.
### `` emdash site `` <a id="emdash-site"></a>
[Section titled “emdash site”](#emdash-site)

Export a whole site to a `.emdash` site package, and import a package into an empty site. The [site transfer guide](/guides/site-transfer/) explains what a package contains, what the target site needs, and how to read an import plan.
The token needs the `admin` scope, which the `` emdash login `` token has, or the matching transfer scopes: `transfer:export` to export, and `transfer:analyze` and `transfer:execute` to import. A token without them fails with `INSUFFICIENT_SCOPE`.
Progress messages always go to stderr, and the result goes to stdout. With `--json`, or when stdout is not a terminal, stdout contains only the JSON result. An error is written as `` { "error": { "code": "…", "message": "…" } } ``. The codes are the server’s error codes, plus `INVALID_ARGUMENT` for bad flags, `PACKAGE_FILE_REQUIRED` when a resumed import still needs the package file, and `UNKNOWN_ERROR`.
The commands retry network failures and `408`, `429`, and `5xx` responses with backoff.
#### `` site export `` <a id="site-export"></a>
[Section titled “site export”](#site-export)

Export the site and write it to a package file:
*Terminal window*

```bash
npx emdash site export --output site.emdash
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--output`"]
  c_0_1["`-o`"]
  c_0_2["Package file to write (required)"]
  c_0_3["-"]
  c_1_0["`--no-comments`"]
  c_1_1["-"]
  c_1_2["Leave comments and comment reactions out"]
  c_1_3["Comments included"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--output` | `-o` | Package file to write (required) |  |
| `--no-comments` |  | Leave comments and comment reactions out | Comments included |


The command starts an export, advances it until it completes, and downloads the package file by file. It checks that the downloaded manifest matches the export’s package digest, and fails with `TRANSFER_PACKAGE_DIGEST_MISMATCH` before writing anything if it does not. It checks each file’s size and SHA-256 digest before writing it. The package is written to `<output>.partial` and renamed to the output path when it is complete.
The command keeps its progress in `<output>.partial.json` and the downloaded files in the `<output>.parts/` directory. Run the same command again after an interruption to resume the same export; files already downloaded are checked and reused, and the command reports how many it reused. Both are deleted when the package is written. The progress file is ignored when it was written for another URL or another comments setting, or when its export failed or expired; the command then starts a new export.
The JSON result contains `operationId`, `output`, `packageDigest`, `files`, `bytes`, and `resumed`.
#### `` site import <file> `` <a id="site-import-file"></a>
[Section titled “site import \<file\>”](#site-import-file)

Import a package in two steps. Analyze it first, then confirm the plan digest that analysis printed:
*Terminal window*

```bash
npx emdash site import site.emdash --analyzenpx emdash site import site.emdash --plan sha256:3f1c… --confirm
```

```mermaid
block-beta
columns 2
  h_0["<b>Option</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`--analyze`"]
  c_0_1["Upload the package, analyze it, and print the import plan"]
  c_1_0["`` --map-principal = ``"]
  c_1_1["With `--analyze`: map a package principal, by ID or email address, to a site user by ID or email address, or to `none..."]
  c_2_0["`--use-target-title`"]
  c_2_1["With `--analyze`: keep this site’s title instead of the package’s"]
  c_3_0["`--use-target-tagline`"]
  c_3_1["With `--analyze`: keep this site’s tagline instead of the package’s"]
  c_4_0["`` --plan ``"]
  c_4_1["The plan digest to execute, as `sha256:` or bare hex. Requires `--confirm`"]
  c_5_0["`--confirm`"]
  c_5_1["Execute the plan given by `--plan`. Requires `--plan`"]
  c_6_0["`--yes`"]
  c_6_1["Alias `-y`. With `cancel` or `abandon`: skip the confirmation prompt"]
```

| Option | Description |
|---|---|
| `--analyze` | Upload the package, analyze it, and print the import plan |
| `` --map-principal <from>=<to> `` | With `--analyze`: map a package principal, by ID or email address, to a site user by ID or email address, or to `none`. Repeatable |
| `--use-target-title` | With `--analyze`: keep this site’s title instead of the package’s |
| `--use-target-tagline` | With `--analyze`: keep this site’s tagline instead of the package’s |
| `` --plan <digest> `` | The plan digest to execute, as `sha256:<hex>` or bare hex. Requires `--confirm` |
| `--confirm` | Execute the plan given by `--plan`. Requires `--plan` |
| `--yes` | Alias `-y`. With `cancel` or `abandon`: skip the confirmation prompt |


`--analyze` verifies the whole package file locally, then finds the site’s existing import of the same package or creates one. It uploads the files the site does not have yet, runs analysis, and prints the plan: the package and plan digests, record counts, sizes, the title and tagline choice, each principal and its mapping, the transformations under “Differences from the source site”, the warnings, and the blockers. If an earlier import of the same package failed, was cancelled or abandoned, or expired, the command warns and starts a new import.
Decisions are stored with the import, so a later `--analyze` run without decision flags keeps them. Each change of decisions produces a new plan digest. Decisions cannot be combined with `--plan`, and `--plan` cannot be combined with `--analyze`.
`` --plan <digest> --confirm `` executes the import only when the digest matches the current plan, then advances it until it completes and prints the receipt. If the plan changed since you reviewed it, the command fails with `TRANSFER_PLAN_DIGEST_MISMATCH`; analyze again and confirm the new digest.
The JSON result of `--analyze` contains `operationId`, `state`, `packageDigest`, `planDigest`, `executable`, and the full `plan`. The JSON result of `--confirm` contains `operationId`, `state` (`complete`), `receipt`, and `receiptDigestValid`, which reports whether the receipt’s `receiptDigest` matches its contents.
These forms operate on an import by its operation ID:
```mermaid
block-beta
columns 2
  h_0["<b>Command</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`` emdash site import status ``"]
  c_0_1["Print the import’s state, stage, progress, digests, and error, and how many files are uploaded. The JSON result is ``..."]
  c_1_0["`` emdash site import resume (file) ``"]
  c_1_1["Continue the import from its current state: finish uploading, finish analysis and print the plan, or finish execution..."]
  c_2_0["`` emdash site import receipt ``"]
  c_2_1["Print the receipt of a complete import, in the same shape as `--confirm`."]
  c_3_0["`` emdash site import cancel ``"]
  c_3_1["Cancel the import. A running import stops after its current batch; what it already wrote stays on the site."]
  c_4_0["`` emdash site import abandon ``"]
  c_4_1["Lift the write block that a failed or cancelled import leaves on the site. What the import wrote is not deleted, so r..."]
```

| Command | Description |
|---|---|
| `` emdash site import status <operation-id> `` | Print the import’s state, stage, progress, digests, and error, and how many files are uploaded. The JSON result is `` { operation, files: { declared, verified } } ``. |
| `` emdash site import resume <operation-id> [file] `` | Continue the import from its current state: finish uploading, finish analysis and print the plan, or finish execution and print the receipt. Pass the package file only while the import is still uploading. |
| `` emdash site import receipt <operation-id> `` | Print the receipt of a complete import, in the same shape as `--confirm`. |
| `` emdash site import cancel <operation-id> `` | Cancel the import. A running import stops after its current batch; what it already wrote stays on the site. |
| `` emdash site import abandon <operation-id> `` | Lift the write block that a failed or cancelled import leaves on the site. What the import wrote is not deleted, so reset the site or set up a new one before importing again. |


`cancel` and `abandon` ask for confirmation. Pass `--yes` to skip the prompt; the prompt is also skipped with `--json` or when stdout is not a terminal. When stdin is not a terminal and neither applies, the command fails with `INVALID_ARGUMENT`. Declining the prompt changes nothing and exits with code `1`. The JSON result of both is `` { operationId, state, operation } ``.
The import commands exit with these codes:
```mermaid
block-beta
columns 2
  h_0["<b>Code</b>"]
  h_1["<b>Meaning</b>"]
  c_0_0["`0`"]
  c_0_1["Success. For `status`, an import that is in progress or complete"]
  c_1_0["`1`"]
  c_1_1["An error, a declined prompt, an import that ended without a receipt, or a receipt whose digest does not match. For `s..."]
  c_2_0["`2`"]
  c_2_1["Analysis finished, but the plan has blockers"]
```

| Code | Meaning |
|---|---|
| `0` | Success. For `status`, an import that is in progress or complete |
| `1` | An error, a declined prompt, an import that ended without a receipt, or a receipt whose digest does not match. For `status`, an import that failed, was cancelled or abandoned, or expired |
| `2` | Analysis finished, but the plan has blockers |


### `` emdash import `` <a id="emdash-import"></a>
[Section titled “emdash import”](#emdash-import)

Convert content exported from another CMS into files on disk.
#### `` import wordpress <file> `` <a id="import-wordpress-file"></a>
[Section titled “import wordpress \<file\>”](#import-wordpress-file)

Convert a WordPress eXtended RSS (WXR) export into JSON files. The command works on local files only. It does not connect to an EmDash site or write to its database; use the admin importer described in [Migrate from WordPress](/migration/from-wordpress/) to import content into a site.
The conversion runs in two steps. First analyze the export and write a migration config, then convert the content with that config:
*Terminal window*

```bash
npx emdash import wordpress export.xmlnpx emdash import wordpress export.xml --execute
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--prepare`"]
  c_0_1["-"]
  c_0_2["Analyze the export and write the migration config. This is the default step"]
  c_0_3["-"]
  c_1_0["`--execute`"]
  c_1_1["-"]
  c_1_2["Convert content using the migration config"]
  c_1_3["-"]
  c_2_0["`--resume`"]
  c_2_1["-"]
  c_2_2["Run `--execute`, skipping entries and attachments that an earlier run converted"]
  c_2_3["-"]
  c_3_0["`--output-dir`"]
  c_3_1["`-o`"]
  c_3_2["Directory for the migration config, converted files, and progress file"]
  c_3_3["`./wordpress-import`"]
  c_4_0["`--config`"]
  c_4_1["-"]
  c_4_2["Migration config path"]
  c_4_3["`/migration-config.json`"]
  c_5_0["`--force`"]
  c_5_1["-"]
  c_5_2["Overwrite an existing migration config in the prepare step"]
  c_5_3["-"]
  c_6_0["`--media-dir`"]
  c_6_1["-"]
  c_6_2["Directory for downloaded attachments"]
  c_6_3["`/media`"]
  c_7_0["`--skip-media`"]
  c_7_1["-"]
  c_7_2["Do not download attachments"]
  c_7_3["Attachments downloaded"]
  c_8_0["`--dry-run`"]
  c_8_1["-"]
  c_8_2["Report the files the step would write without writing them"]
  c_8_3["-"]
  c_9_0["`--verbose`"]
  c_9_1["`-v`"]
  c_9_2["Log each converted entry and attachment"]
  c_9_3["-"]
  c_10_0["`--json`"]
  c_10_1["-"]
  c_10_2["Write the result to stdout as JSON instead of progress messages"]
  c_10_3["-"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--prepare` |  | Analyze the export and write the migration config. This is the default step |  |
| `--execute` |  | Convert content using the migration config |  |
| `--resume` |  | Run `--execute`, skipping entries and attachments that an earlier run converted |  |
| `--output-dir` | `-o` | Directory for the migration config, converted files, and progress file | `./wordpress-import` |
| `--config` |  | Migration config path | `<output-dir>/migration-config.json` |
| `--force` |  | Overwrite an existing migration config in the prepare step |  |
| `--media-dir` |  | Directory for downloaded attachments | `<output-dir>/media` |
| `--skip-media` |  | Do not download attachments | Attachments downloaded |
| `--dry-run` |  | Report the files the step would write without writing them |  |
| `--verbose` | `-v` | Log each converted entry and attachment |  |
| `--json` |  | Write the result to stdout as JSON instead of progress messages |  |


`--prepare` cannot be combined with `--execute` or `--resume`. Pass the same `--output-dir` and `--config` values to every step. The prepare step exits with code `1` instead of replacing a migration config that already exists; pass `--force` to overwrite it.
The prepare step writes these files to the output directory:
- `migration-config.json` maps each WordPress post type to a collection and each post-meta key to a field. Set `enabled` to `false` to leave a post type or field out, or change `collection` or `field` to rename the target.
- `suggested-live.config.ts` lists the collections and fields to create in the admin under **Content Types**.

The execute step converts Gutenberg and Classic Editor markup to Portable Text and writes one file per entry to `<output-dir>/<collection>/<slug>.json`. Each `collection` value is converted to a valid collection slug before it is used as a directory name. WordPress posts with the status `future` are written with the status `scheduled` and a `scheduledAt` date. Password-protected posts are written with the status `draft` whatever their WordPress status, and the step lists them in its output and in the `passwordProtected` field of the `--json` result. Entries are named by slug, so two entries in the same collection with the same slug, such as translations, write the same file. The step also writes `_redirects.json`, which maps each WordPress URL to its converted path, and `.wp-migration-progress.json`.
Unless you pass `--skip-media`, the execute step downloads every attachment URL into the media directory. An attachment under `/wp-content/uploads/` keeps its upload path, such as `<media-dir>/2025/01/hero.jpg`; any other attachment is saved under a directory named after its WordPress ID. The WordPress site must be reachable, and URLs that resolve to private network addresses are refused.
The progress file records the WordPress IDs of converted entries and downloaded attachments. It is saved after every 50 converted entries and when the step finishes. After an interruption or failed items, run the step again with `--resume` to skip the IDs already recorded. An attachment is downloaded again when its file is missing from the media directory:
*Terminal window*

```bash
npx emdash import wordpress export.xml --resume
```

The command exits with code `1` when an entry or attachment fails, and lists the failures in the `errors` array of the progress file. A `--resume` run removes the failures of items that it now converts. With `--json`, the result contains `phase`, `dryRun`, `summary`, `files`, `errors`, and `nextSteps`.
### `` emdash export-seed `` <a id="emdash-export-seed"></a>
[Section titled “emdash export-seed”](#emdash-export-seed)

Export database schema and content as a seed file. Works directly on a local SQLite file.
The database must have every migration known to the installed EmDash version. If the command
reports pending migrations, run `` npx emdash migrate ``, then export again. If the database was
migrated by a newer EmDash version, upgrade the installed version before exporting. The export
opens the database read-only and never applies migrations itself.
*Terminal window*

```bash
npx emdash export-seed [options] > seed.json
```

#### Options <a id="options-5"></a>
[Section titled “Options”](#options-5)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Alias</b>"]
  h_2["<b>Description</b>"]
  h_3["<b>Default</b>"]
  c_0_0["`--database`"]
  c_0_1["`-d`"]
  c_0_2["Database file path"]
  c_0_3["`./data.db`"]
  c_1_0["`--cwd`"]
  c_1_1["-"]
  c_1_2["Working directory"]
  c_1_3["Current directory"]
  c_2_0["`--with-content`"]
  c_2_1["-"]
  c_2_2["Include content (all or comma-separated collections)"]
  c_2_3["-"]
  c_3_0["`--pretty` / `--no-pretty`"]
  c_3_1["-"]
  c_3_2["Enable or disable indented JSON output"]
  c_3_3["Pretty output enabled"]
  c_4_0["`--media-base-url`"]
  c_4_1["-"]
  c_4_2["Public URL of the site, used to write absolute `$media` URLs"]
  c_4_3["-"]
```

| Option | Alias | Description | Default |
|---|---|---|---|
| `--database` | `-d` | Database file path | `./data.db` |
| `--cwd` |  | Working directory | Current directory |
| `--with-content` |  | Include content (all or comma-separated collections) |  |
| `--pretty` / `--no-pretty` |  | Enable or disable indented JSON output | Pretty output enabled |
| `--media-base-url` |  | Public URL of the site, used to write absolute `$media` URLs |  |


#### Output format <a id="output-format"></a>
[Section titled “Output format”](#output-format)

The exported seed file includes:
- **Settings**: Site title, tagline, social links
- **Collections**: All collection definitions with fields
- **Block types**: Every retained version and each type’s active version pointer
- **Taxonomies**: Taxonomy definitions and terms
- **Menus**: Navigation menus with items
- **Redirects**: Redirect rules with status 301, 302, 307, or 308
- **Widget Areas**: Widget areas and widgets
- **Sections**: Reusable content blocks
- **Content** (if requested): Entries with `$media` references and `$ref:` syntax for portability

Scheduled entries are exported as drafts, because a seed has no field for a publish time. The export leaves out, with a warning on stderr, anything `` emdash seed `` would reject: redirect rules with status 410 or 451, extra rules that share a source (possible in older databases), and sections whose slug contains characters other than lowercase letters, digits, and hyphens.
#### Media URLs <a id="media-urls"></a>
[Section titled “Media URLs”](#media-urls)

`` emdash seed `` downloads each `$media` URL and uploads the file to the target site’s storage, so it needs an absolute `http` or `https` URL it can reach. Pass the source site’s public URL to write absolute URLs:
*Terminal window*

```bash
npx emdash export-seed --with-content=all --media-base-url=https://example.com > seed.json
```

The site must serve its media from `/_emdash/api/media/file/` under that URL while the seed is applied, and the URL must not point at `localhost` or a private network address, which `` emdash seed `` refuses to download from. Without `--media-base-url`, `$media` URLs are site-relative paths that `` emdash seed `` skips, leaving the fields empty, and the export prints a warning on stderr.
Image and file fields, and image sub-fields of repeaters, are exported as `$media` references. Images inside Portable Text fields keep their stored media ID and URL, which do not resolve on a different site.
### `` emdash secrets `` <a id="emdash-secrets"></a>
[Section titled “emdash secrets”](#emdash-secrets)

Generate and inspect the key used to encrypt plugin secrets.
#### `` secrets generate `` <a id="secrets-generate"></a>
[Section titled “secrets generate”](#secrets-generate)

Generate an `EMDASH_ENCRYPTION_KEY` for your deployment. The key is used to
encrypt plugin secrets at rest.
*Terminal window*

```bash
npx emdash secrets generate
```

Prints the new key to stdout. Pipe it into your secret store, or write it
straight to your local `.env` file with `--write`. Wrangler and the Cloudflare
Vite plugin read that file in local development. A standalone Node server does
not load `.env` automatically; load it through the process manager or provide
the key through the server’s process environment. The [Node.js deployment
guide](/deployment/nodejs/#build-and-run) shows the local command.
*Terminal window*

```bash
npx emdash secrets generate --write .env
```

`--write` refuses to overwrite an existing entry without `--force`. To rotate a deployment with existing encrypted data, prepend the generated key to the existing value and separate the keys with a comma. EmDash encrypts new values with the first key and uses older entries for decryption by `kid`. Re-save every plugin secret before removing an old key. EmDash does not currently list the key IDs still used by stored settings, so keep an inventory of the credentials you resave and verify each integration before removing its old key.
#### `` secrets fingerprint <key> `` <a id="secrets-fingerprint-key"></a>
[Section titled “secrets fingerprint \<key\>”](#secrets-fingerprint-key)

Print the 8-character fingerprint (kid) of a key without exposing its
value. This is useful in CI for verifying the right key was deployed. The following command prints a key’s fingerprint:
*Terminal window*

```bash
npx emdash secrets fingerprint emdash_enc_v1_...
```

## Generated files <a id="generated-files"></a>
[Section titled “Generated files”](#generated-files)

### `emdash-env.d.ts` <a id="emdash-envdts"></a>
[Section titled “emdash-env.d.ts”](#emdash-envdts)

The Astro integration generates `emdash-env.d.ts` in the project root when the local development server starts. It refreshes the file after schema changes made through the running development site. The declarations augment `EmDashCollections`, so calls such as `getEmDashCollection("posts")` infer the fields defined in the local database.
This file is automatic and belongs to the local Astro development workflow. You do not need to run `` emdash types `` to create it.
### `.emdash/types.ts` <a id="emdashtypests"></a>
[Section titled “.emdash/types.ts”](#emdashtypests)

The `` emdash types `` command fetches a running instance’s schema and writes standalone TypeScript interfaces. Use it when the schema lives on a remote EmDash instance, when tooling needs a file at a custom path, or when the local Astro development server is not running:
*.emdash/types.ts*

```ts
// Generated by EmDash CLI// Do not edit manually - run `emdash types` to regenerate
import type { PortableTextBlock } from "emdash";
export interface Post {  id: string;  slug: string | null;  status: string;  title: string;  content?: PortableTextBlock[];  createdAt: Date;  updatedAt: Date;  publishedAt: Date | null;  bylines?: ContentBylineCredit[];  terms?: Record<string, TaxonomyTerm[]>;}
```

The remote output contains standalone collection interfaces and does not augment `EmDashCollections`. It changes only when you run `` emdash types ``; `emdash-env.d.ts` uses module augmentation and refreshes as part of local development.
### `.emdash/schema.json` <a id="emdashschemajson"></a>
[Section titled “.emdash/schema.json”](#emdashschemajson)

The command also writes a raw schema export named `schema.json` beside the selected TypeScript output. With the default output path, the file is `.emdash/schema.json`:
*.emdash/schema.json*

```json
{  "version": "a1b2c3d4",  "collections": [    {      "slug": "posts",      "label": "Posts",      "fields": [...]    }  ]}
```

## Environment variables <a id="environment-variables"></a>
[Section titled “Environment variables”](#environment-variables)

```mermaid
block-beta
columns 2
  h_0["<b>Variable</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`EMDASH_DATABASE_URL`"]
  c_0_1["Override database URL"]
  c_1_0["`EMDASH_TOKEN`"]
  c_1_1["Auth token for remote operations"]
  c_2_0["`EMDASH_URL`"]
  c_2_1["Default URL for commands using the shared remote client, `login`, `logout`, and `whoami`"]
  c_3_0["`EMDASH_HEADERS`"]
  c_3_1["Newline-separated custom request headers for the shared remote client and `login`"]
  c_4_0["`EMDASH_ENCRYPTION_KEY`"]
  c_4_1["Key for encrypting plugin secrets at rest. Operator-provided — never stored in the database. Generate with `` emdash ..."]
  c_5_0["`EMDASH_PREVIEW_SECRET`"]
  c_5_1["Optional override for preview HMAC secret. When unset, EmDash generates and persists one in the options table."]
  c_6_0["`EMDASH_IP_SALT`"]
  c_6_1["Optional override for the commenter-IP hash salt. When unset, EmDash generates and persists one in the options table."]
  c_7_0["`EMDASH_AUTH_SECRET`"]
  c_7_1["Legacy. Used as the IP-salt source if set, so existing installs keep stable commenter-IP hashes across upgrade. New i..."]
```

| Variable | Description |
|---|---|
| `EMDASH_DATABASE_URL` | Override database URL |
| `EMDASH_TOKEN` | Auth token for remote operations |
| `EMDASH_URL` | Default URL for commands using the shared remote client, `login`, `logout`, and `whoami` |
| `EMDASH_HEADERS` | Newline-separated custom request headers for the shared remote client and `login` |
| `EMDASH_ENCRYPTION_KEY` | Key for encrypting plugin secrets at rest. Operator-provided — never stored in the database. Generate with `` emdash secrets generate ``. |
| `EMDASH_PREVIEW_SECRET` | Optional override for preview HMAC secret. When unset, EmDash generates and persists one in the options table. |
| `EMDASH_IP_SALT` | Optional override for the commenter-IP hash salt. When unset, EmDash generates and persists one in the options table. |
| `EMDASH_AUTH_SECRET` | Legacy. Used as the IP-salt source if set, so existing installs keep stable commenter-IP hashes across upgrade. New installs should not set this. |


## Package scripts <a id="package-scripts"></a>
[Section titled “Package scripts”](#package-scripts)

Add common commands as `package.json` scripts for convenience:
*package.json*

```json
{  "scripts": {    "dev": "astro dev",    "types": "emdash types",    "export-seed": "emdash export-seed",    "db:reset": "rm -f data.db data.db-wal data.db-shm"  }}
```

Stop the dev server and any other processes using the database before running `db:reset`. This permanently deletes the local SQLite database, including committed data in its write-ahead log (`data.db-wal`). If the main file is missing but `data.db-wal` or `data.db-shm` remains, EmDash refuses to create a replacement database. To recover from an accidental rename, restore the original main file and preserve these sidecars instead of running `db:reset`.
## General exit codes <a id="general-exit-codes"></a>
[Section titled “General exit codes”](#general-exit-codes)

Most commands use `0` for success and `1` for an error. `` emdash migrate `` also uses codes `2`, `3`, `4`, and `130` for the specific outcomes listed in its [exit-code table](#exit-codes). `` emdash site import `` uses `2` when the import plan has blockers.
```mermaid
block-beta
columns 2
  h_0["<b>Code</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`0`"]
  c_0_1["Success"]
  c_1_0["`1`"]
  c_1_1["Error (configuration, network, database)"]
```

| Code | Description |
|---|---|
| `0` | Success |
| `1` | Error (configuration, network, database) |
