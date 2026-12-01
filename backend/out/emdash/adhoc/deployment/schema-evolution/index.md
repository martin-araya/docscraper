---
title: Evolve a deployed site's schema | EmDash
source_url: https://docs.emdashcms.com/deployment/schema-evolution
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.103982Z'
content_hash: e9622ed72b410553e20e672252cda2b276650cace87101b89cb5f74b646b6fc1
breadcrumbs: []
parent: null
order: 19
license: null
---

# Evolve a deployed site's schema <a id="_top"></a>

EmDash stores collections, fields, and taxonomies in the database beside the content. Use this guide to change that live content model without confusing it with a code deploy, a first-time seed, or an EmDash core migration. The examples use Cloudflare D1; the same separation applies to every [database adapter](/deployment/database/).
## What changes what <a id="what-changes-what"></a>
[Section titled “What changes what”](#what-changes-what)

A site goes through four distinct workflows. Each one touches a different layer:
```mermaid
block-beta
columns 3
  h_0["<b>Workflow</b>"]
  h_1["<b>What changes</b>"]
  h_2["<b>How</b>"]
  c_0_0["Content editing"]
  c_0_1["Entries, media, settings"]
  c_0_2["Admin panel or content API"]
  c_1_0["Code deploy"]
  c_1_1["Templates, config, EmDash version"]
  c_1_2["`` wrangler deploy `` — may migrate EmDash-managed database tables"]
  c_2_0["First-time bootstrap"]
  c_2_1["Everything, from empty"]
  c_2_2["Migrations + seed file + setup wizard, automatic on first boot"]
  c_3_0["Schema evolution"]
  c_3_1["Collections, fields, taxonomies"]
  c_3_2["Admin panel or `` emdash schema `` against the live site (this page)"]
```

| Workflow | What changes | How |
|---|---|---|
| Content editing | Entries, media, settings | Admin panel or [content API](/reference/api/) |
| Code deploy | Templates, config, EmDash version | `` wrangler deploy `` — may migrate EmDash-managed database tables |
| First-time bootstrap | Everything, from empty | Migrations + seed file + setup wizard, automatic on first boot |
| Schema evolution | Collections, fields, taxonomies | Admin panel or `` emdash schema `` against the live site (this page) |


The seed file only participates in the third row. Its schema and structure are applied once, on the first request before the setup wizard has been completed. Deploying a changed seed file against an existing database does nothing — evolving a live site’s schema always happens through the admin panel or the API.
## Change the schema in the admin panel <a id="change-the-schema-in-the-admin-panel"></a>
[Section titled “Change the schema in the admin panel”](#change-the-schema-in-the-admin-panel)

The admin panel is the primary way to evolve a deployed site. Open **Content Types** in the admin and add, edit, or remove collections and fields. Changes take effect immediately — the content API, the loader, and the editing UI all read the schema from the database at runtime.
See [Collections & Fields](/concepts/collections/) for the available field types, validation rules, and widget options.
After changing the schema, regenerate the TypeScript types your templates use. The `` emdash types `` command reads the schema from a running instance, so it can point at the deployed site directly:
*Terminal window*

```bash
npx emdash types --url https://example.com
```

## Change the schema from the CLI <a id="change-the-schema-from-the-cli"></a>
[Section titled “Change the schema from the CLI”](#change-the-schema-from-the-cli)

The `` emdash schema `` commands talk to a running instance over its REST API, so they work against a deployed site the same way they work against local dev. Authenticate once with the device flow:
*Terminal window*

```bash
npx emdash login --url https://example.com
```

Alternatively, create an API token in the admin under **Settings → API Tokens** and pass it with `--token` or the `EMDASH_TOKEN` environment variable — useful for CI.
Then evolve the schema with the same commands you would use locally:
*Terminal window*

```bash
npx emdash schema add-field posts subtitle --type string --label "Subtitle" --url https://example.comnpx emdash schema remove-field posts legacy_field --url https://example.comnpx emdash schema create projects --label Projects --url https://example.com
```

These commands can be checked into a script so each environment receives the same ordered change. The commands are not automatically idempotent: rerunning `create` or `add-field` against an object that already exists can fail. Inspect the target with `` emdash schema list `` or `get`, record which environment completed each step, and stop on the first error.
See the [CLI reference](/reference/cli/#emdash-schema) for the full command list.
## Keep the seed file in sync <a id="keep-the-seed-file-in-sync"></a>
[Section titled “Keep the seed file in sync”](#keep-the-seed-file-in-sync)

The seed file embedded in your build determines what a **fresh** database initializes to: a new preview environment, a disaster-recovery rebuild, or a second deployment of the same site. If the seed still describes the starter blog while production has evolved into something else, every fresh environment bootstraps with the wrong model.
The build embeds the first seed file found at `.emdash/seed.json`, the path in `package.json#emdash.seed`, or `seed/seed.json`. If none is present, a built-in default seed (the starter blog model) is embedded, and `` astro dev `` logs a warning.
After evolving a deployed site’s schema, export the live model back into your repository. `` emdash export-seed `` reads a local SQLite file. Create the SQL files as described in [Create an offsite D1 dump](/guides/backups/#create-an-offsite-d1-dump), load the tables and rows into a local database, and export the seed:
*Terminal window*

```bash
sqlite3 prod.db < backup-schema.sqlsqlite3 prod.db < backup-folders.sqlsqlite3 prod.db < backup-data.sqlnpx emdash export-seed --database prod.db > .emdash/seed.json
```

The exported seed contains the settings, collections, taxonomies, menus, redirects, widget areas, and sections of the live site. Add `--with-content` to include entries. Commit the updated `.emdash/seed.json` together with the code that depends on the new schema, so a fresh environment always bootstraps to a model the code understands.
## Rehearse changes on a preview environment <a id="rehearse-changes-on-a-preview-environment"></a>
[Section titled “Rehearse changes on a preview environment”](#rehearse-changes-on-a-preview-environment)

A destructive schema change (removing a field, restructuring a collection) is safest rehearsed against a disposable copy of production.
1. Create a separate preview D1 database and let Wrangler add it to the `preview` environment:

Confirm that `env.preview.d1_databases` contains the new database name and UUID. Bindings are not inherited from the top-level Wrangler configuration.

*Terminal window*

```bash
npx wrangler d1 create emdash-db-preview \  --binding DB --env preview --update-config
```
2. Create the SQL files from production as described in [Create an offsite D1 dump](/guides/backups/#create-an-offsite-d1-dump), then import them in order through the preview environment’s `DB` binding:

The preview site rebuilds its search index on the first call to the search API, as described in that section.

*Terminal window*

```bash
npx wrangler d1 execute DB --env preview --remote --file=./backup-schema.sqlnpx wrangler d1 execute DB --env preview --remote --file=./backup-folders.sqlnpx wrangler d1 execute DB --env preview --remote --file=./backup-data.sqlnpx wrangler d1 execute DB --env preview --remote --file=./backup-indexes.sql
```
3. Build the project, deploy it to the preview environment, then run the schema change against the preview URL:

*Terminal window*

```bash
npm run buildnpx wrangler deploy --env previewnpx emdash schema remove-field posts legacy_field --url https://preview.example.com
```
4. Verify the public pages, admin forms, generated types, and any template that reads the changed fields. Take a fresh production database backup, then run the same commands once against production.

## Recover from a wrong turn <a id="recover-from-a-wrong-turn"></a>
[Section titled “Recover from a wrong turn”](#recover-from-a-wrong-turn)

- **A field was removed by mistake.** The column and its data are gone from the live database. Restore from a D1 [Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/) point-in-time backup, or re-add the field and restore its values from an earlier [offsite D1 dump](/guides/backups/#create-an-offsite-d1-dump).
- **A fresh environment bootstrapped with the wrong model.** The embedded seed was stale or missing. Update `.emdash/seed.json` (see [Keep the seed file in sync](#keep-the-seed-file-in-sync)), rebuild, and point the deploy at an empty database to bootstrap again.
- **The schema and the templates disagree.** Deploys and schema changes are independent, so order them deliberately: additive schema changes (new collection, new optional field) go first, then the code that uses them. For removals, deploy the code that stops using the field first, then remove the field.