---
title: Choose a database | EmDash
source_url: https://docs.emdashcms.com/deployment/database
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.402868Z'
content_hash: b48c9ea1124857acf1ae213825ad56c418fa7c5271ea2b5811417776f7f66d1b
breadcrumbs: []
parent: null
order: 14
license: null
---

# Choose a database <a id="_top"></a>

Choose one database adapter for each deployment. The database holds the content model, entries, users, settings, and plugin data. Media binaries belong in a separate [storage backend](/deployment/storage/).
## Overview <a id="overview"></a>
[Section titled “Overview”](#overview)

```mermaid
block-beta
columns 3
  h_0["<b>Database</b>"]
  h_1["<b>Use it when</b>"]
  h_2["<b>Runtime</b>"]
  c_0_0["**SQLite**"]
  c_0_1["One Node.js process has a persistent disk"]
  c_0_2["Node.js or local dev"]
  c_1_0["**D1**"]
  c_1_1["The site runs on Cloudflare Workers and should use Cloudflare SQL"]
  c_1_2["Cloudflare Workers"]
  c_2_0["**Hyperdrive**"]
  c_2_1["The site runs on Workers and must use an existing PostgreSQL origin"]
  c_2_2["Cloudflare Workers"]
  c_3_0["**PostgreSQL**"]
  c_3_1["Several Node.js processes need one shared database"]
  c_3_2["Node.js"]
  c_4_0["**libSQL**"]
  c_4_1["A Node.js deployment needs a remote SQLite-compatible database"]
  c_4_2["Node.js"]
```

| Database | Use it when | Runtime |
|---|---|---|
| **SQLite** | One Node.js process has a persistent disk | Node.js or local dev |
| **D1** | The site runs on Cloudflare Workers and should use Cloudflare SQL | Cloudflare Workers |
| **Hyperdrive** | The site runs on Workers and must use an existing PostgreSQL origin | Cloudflare Workers |
| **PostgreSQL** | Several Node.js processes need one shared database | Node.js |
| **libSQL** | A Node.js deployment needs a remote SQLite-compatible database | Node.js |


Built-in full-text search is available only with SQLite-family databases (SQLite, D1, and libSQL) that provide FTS5. It is unavailable with PostgreSQL, including PostgreSQL accessed through Hyperdrive. See the [Search API reference](/reference/rest-api/#search) for the error returned by search endpoints on unsupported databases.
D1 is the default for the Cloudflare templates. SQLite is the simplest Node.js option, but it requires one writable persistent volume and operational database backups.
## SQLite <a id="sqlite"></a>
[Section titled “SQLite”](#sqlite)

SQLite uses Node.js’s built-in database driver and is the simplest option for Node.js deployments.
*astro.config.mjs*

```js
import { sqlite } from "emdash/db";
export default defineConfig({  integrations: [    emdash({      database: sqlite({ url: "file:./data.db" }),    }),  ],});
```

### Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`url`"]
  c_0_1["`string`"]
  c_0_2["File path with `file:` prefix"]
```

| Option | Type | Description |
|---|---|---|
| `url` | `string` | File path with `file:` prefix |


### File Path <a id="file-path"></a>
[Section titled “File Path”](#file-path)

The `url` must start with `file:`:
```js
// Relative pathdatabase: sqlite({ url: "file:./data/emdash.db" });
// Absolute pathdatabase: sqlite({ url: "file:/var/data/emdash.db" });
// From environment variabledatabase: sqlite({ url: `file:${process.env.DATABASE_PATH}` });
```

### Write-ahead logging <a id="write-ahead-logging"></a>
[Section titled “Write-ahead logging”](#write-ahead-logging)

EmDash opens SQLite databases in [write-ahead logging (WAL) mode](https://sqlite.org/wal.html). While the site runs, SQLite keeps two extra files next to the database, such as `emdash.db-wal` and `emdash.db-shm`. The process needs write access to the database directory to create them.
The `-wal` file can hold committed changes that are not yet in the main database file. Back up with SQLite’s backup command instead of copying only the `.db` file. See [SQLite backup and recovery](/guides/backups/#back-up-sqlite-and-local-libsql).
If the main database file is missing but a `-wal` or `-shm` file remains, EmDash refuses to create a replacement database to protect uncheckpointed content. Stop all processes using the database and restore the original main file, preserving the sidecars. See [restore and reset guidance](/reference/cli/#package-scripts) for accidental renames and intentional resets.
Before moving or restoring a database, stop all processes using it and keep the main file with its matching `-wal` and `-shm` files. Do not pair a restored main file with sidecars from a replacement database: EmDash cannot detect that mismatch, and SQLite can replay unrelated WAL data over the restored file.
WAL requires shared memory, so keep the database on a local disk or block volume rather than a network filesystem such as NFS or SMB.
## Cloudflare D1 <a id="cloudflare-d1"></a>
[Section titled “Cloudflare D1”](#cloudflare-d1)

D1 is Cloudflare’s serverless SQLite database. Use it when deploying to Cloudflare Workers.
*astro.config.mjs*

```js
import { d1 } from "@emdash-cms/cloudflare";
export default defineConfig({  integrations: [    emdash({      database: d1({ binding: "DB" }),    }),  ],});
```

### Configuration <a id="configuration-1"></a>
[Section titled “Configuration”](#configuration-1)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`binding`"]
  c_0_1["`string`"]
  c_0_2["—"]
  c_0_3["D1 binding name from `wrangler.jsonc`"]
  c_1_0["`session`"]
  c_1_1["`string`"]
  c_1_2["`'disabled'`"]
  c_1_3["D1 Sessions API mode (see below)"]
  c_2_0["`bookmarkCookie`"]
  c_2_1["`string`"]
  c_2_2["`'__em_d1_bookmark'`"]
  c_2_3["Cookie name for session bookmarks"]
  c_3_0["`coalesce`"]
  c_3_1["`boolean`"]
  c_3_2["`false`"]
  c_3_3["Experimental: batch reads issued together into one round trip (see below)"]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `binding` | `string` | — | D1 binding name from `wrangler.jsonc` |
| `session` | `string` | `"disabled"` | D1 Sessions API mode (see below) |
| `bookmarkCookie` | `string` | `"__em_d1_bookmark"` | Cookie name for session bookmarks |
| `coalesce` | `boolean` | `false` | Experimental: batch reads issued together into one round trip (see below) |


### Wrangler binding <a id="wrangler-binding"></a>
[Section titled “Wrangler binding”](#wrangler-binding)

- [wrangler.jsonc](#tab-panel-0-0)
- [wrangler.toml](#tab-panel-0-1)

```jsonc
{  "d1_databases": [    {      "binding": "DB",      "database_name": "emdash-db"    }  ]}
```

```toml
[[d1_databases]]binding = "DB"database_name = "emdash-db"
```

Wrangler can provision a missing D1 database from this binding during deployment. EmDash migrations are a separate step. Follow [Deploy to Cloudflare](/deployment/cloudflare/) for the complete binding set and [Manage core database migrations](/deployment/core-migrations/) for the migration runbook.
### Read replicas <a id="read-replicas"></a>
[Section titled “Read replicas”](#read-replicas)

D1 supports [read replication](https://developers.cloudflare.com/d1/configuration/read-replication/) to lower read latency for globally distributed sites. When enabled, read queries are routed to nearby replicas instead of always hitting the primary database.
EmDash uses the D1 Sessions API to manage this transparently. Enable it with the `session` option:
*astro.config.mjs*

```js
import { d1 } from "@emdash-cms/cloudflare";
export default defineConfig({  integrations: [    emdash({      database: d1({        binding: "DB",        session: "auto",        coalesce: true,      }),    }),  ],});
```

A session runs the queries of a request one at a time, to keep its bookmark in order. Without `coalesce`, every query of a page therefore waits for the previous one. The experimental `coalesce` option sends reads that a request issues together as one D1 batch, so they share a round trip. This pays off even without read replication, so the Cloudflare templates enable both options. It also lets EmDash batch the site settings, menus, widget areas, and taxonomy terms of an HTML page into one round trip at the start of the request; without `coalesce`, EmDash skips that preload. With `coalesce`, a read and a write started together may run write-first, so await a read before a write that must not affect it.
#### Session modes <a id="session-modes"></a>
[Section titled “Session modes”](#session-modes)

```mermaid
block-beta
columns 2
  h_0["<b>Mode</b>"]
  h_1["<b>Behavior</b>"]
  c_0_0["`'disabled'`"]
  c_0_1["No sessions. All queries go to primary. Default."]
  c_1_0["`'auto'`"]
  c_1_1["Anonymous requests read from the nearest replica. Authenticated users get read-your-writes consistency via bookmark c..."]
  c_2_0["`'primary-first'`"]
  c_2_1["Like `'auto'`, but the first query always goes to the primary. Use for sites with very frequent writes."]
```

| Mode | Behavior |
|---|---|
| `"disabled"` | No sessions. All queries go to primary. Default. |
| `"auto"` | Anonymous requests read from the nearest replica. Authenticated users get read-your-writes consistency via bookmark cookies. |
| `"primary-first"` | Like `"auto"`, but the first query always goes to the primary. Use for sites with very frequent writes. |


#### How it works <a id="how-it-works"></a>
[Section titled “How it works”](#how-it-works)

- **Anonymous visitors** get `first-unconstrained` — reads go to the nearest replica for the lowest latency. Since anonymous users never write, they don’t need consistency guarantees.
- **Authenticated users** (editors, authors) get bookmark-based sessions. After a write, a bookmark cookie ensures the next request sees at least that state.
- **Write requests** (`POST`, `PUT`, `DELETE`) always start at the primary database.
- **Build-time queries** (Astro content collections) bypass sessions entirely and use the primary directly.

## libSQL <a id="libsql"></a>
[Section titled “libSQL”](#libsql)

libSQL is a fork of SQLite that supports remote connections. Use it when you need a remote database without Cloudflare D1.
*astro.config.mjs*

```js
import { libsql } from "emdash/db";
export default defineConfig({  integrations: [    emdash({      database: libsql({        url: process.env.LIBSQL_DATABASE_URL,        authToken: process.env.LIBSQL_AUTH_TOKEN,      }),    }),  ],});
```

### Configuration <a id="configuration-2"></a>
[Section titled “Configuration”](#configuration-2)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`url`"]
  c_0_1["`string`"]
  c_0_2["Database URL (`libsql://...` or `file:...`)"]
  c_1_0["`authToken`"]
  c_1_1["`string`"]
  c_1_2["Runtime auth token for remote databases (optional for local)"]
  c_2_0["`migrationAuthTokenEnv`"]
  c_2_1["`string`"]
  c_2_2["Migration token variable name (default `TURSO_AUTH_TOKEN`)"]
```

| Option | Type | Description |
|---|---|---|
| `url` | `string` | Database URL (`libsql://...` or `file:...`) |
| `authToken` | `string` | Runtime auth token for remote databases (optional for local) |
| `migrationAuthTokenEnv` | `string` | Migration token variable name (default `TURSO_AUTH_TOKEN`) |


### Local development <a id="local-development"></a>
[Section titled “Local development”](#local-development)

Use a local libSQL file during development:
```js
database: libsql({ url: "file:./data.db" });
```

## PostgreSQL <a id="postgresql"></a>
[Section titled “PostgreSQL”](#postgresql)

PostgreSQL is supported for Node.js deployments that need a full relational database.
*astro.config.mjs*

```js
import { postgres } from "emdash/db";
export default defineConfig({  integrations: [    emdash({      database: postgres({        connectionString: process.env.DATABASE_URL,      }),    }),  ],});
```

### Configuration <a id="configuration-3"></a>
[Section titled “Configuration”](#configuration-3)

You can connect with a connection string or individual parameters:
```js
// Connection stringdatabase: postgres({  connectionString: "postgres://user:password@localhost:5432/emdash",});
// Individual parametersdatabase: postgres({  host: "localhost",  port: 5432,  database: "emdash",  user: "emdash",  password: process.env.DB_PASSWORD,  ssl: true,});
```

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`connectionString`"]
  c_0_1["`string`"]
  c_0_2["PostgreSQL connection URL"]
  c_1_0["`host`"]
  c_1_1["`string`"]
  c_1_2["Database host"]
  c_2_0["`port`"]
  c_2_1["`number`"]
  c_2_2["Database port"]
  c_3_0["`database`"]
  c_3_1["`string`"]
  c_3_2["Database name"]
  c_4_0["`user`"]
  c_4_1["`string`"]
  c_4_2["Database user"]
  c_5_0["`password`"]
  c_5_1["`string`"]
  c_5_2["Database password"]
  c_6_0["`ssl`"]
  c_6_1["`boolean`"]
  c_6_2["Enable SSL"]
  c_7_0["`pool.min`"]
  c_7_1["`number`"]
  c_7_2["Minimum pool connections (default 0)"]
  c_8_0["`pool.max`"]
  c_8_1["`number`"]
  c_8_2["Maximum pool connections (default 10)"]
  c_9_0["`pool.connectionTimeoutMillis`"]
  c_9_1["`number`"]
  c_9_2["Maximum connection wait (pg default: 0, no timeout)"]
  c_10_0["`pool.idleTimeoutMillis`"]
  c_10_1["`number`"]
  c_10_2["Idle-client lifetime (pg default: 10,000 ms)"]
  c_11_0["`migrationConnectionStringEnv`"]
  c_11_1["`string`"]
  c_11_2["Migration connection-string variable name (default `DATABASE_URL`)"]
```

| Option | Type | Description |
|---|---|---|
| `connectionString` | `string` | PostgreSQL connection URL |
| `host` | `string` | Database host |
| `port` | `number` | Database port |
| `database` | `string` | Database name |
| `user` | `string` | Database user |
| `password` | `string` | Database password |
| `ssl` | `boolean` | Enable SSL |
| `pool.min` | `number` | Minimum pool connections (default 0) |
| `pool.max` | `number` | Maximum pool connections (default 10) |
| `pool.connectionTimeoutMillis` | `number` | Maximum connection wait (pg default: 0, no timeout) |
| `pool.idleTimeoutMillis` | `number` | Idle-client lifetime (pg default: 10,000 ms) |
| `migrationConnectionStringEnv` | `string` | Migration connection-string variable name (default `DATABASE_URL`) |


Set `pool.connectionTimeoutMillis` to a nonzero value to bound how long a request waits when PostgreSQL is unreachable or no pooled connection becomes available. Set `pool.idleTimeoutMillis` to `0` to keep idle clients open until the pool closes. Omitting either option preserves the pg default.
### Database role requirements <a id="database-role-requirements"></a>
[Section titled “Database role requirements”](#database-role-requirements)

EmDash creates and updates its own PostgreSQL tables. Core migrations create and alter system and collection tables, content types create `ec_*` tables, and adding or removing a field alters its collection table. The configured PostgreSQL role therefore needs schema authority for the lifetime of the site, not only during initial setup.
Use one canonical role for EmDash. It needs:
- `CONNECT` on the database;
- `USAGE` and `CREATE` on the active schema;
- ownership of every EmDash table and function, either directly or through membership with `INHERIT` in the owning role; and
- `SELECT`, `INSERT`, `UPDATE`, and `DELETE` on those tables.

It does not need to be a superuser, have `CREATEDB` or `CREATEROLE`, or create extensions. PostgreSQL does not provide an `ALTER` or `DROP` table grant: those operations belong to the object owner and roles that inherit its privileges. Granting `ALL` on a table to a different role does not make that role an owner. EmDash does not run `` SET ROLE ``, so membership configured without inheritance is not sufficient.
Most installations can use the database’s existing schema, commonly `public`. This is the simplest option when the database is dedicated to EmDash. In the examples below, `emdash_app` is the login role in EmDash’s connection string; use an existing provider role or create a dedicated login. Grant it access with an administrative connection, substituting your database, schema, and role names:
```sql
GRANT CONNECT ON DATABASE app TO emdash_app;GRANT USAGE, CREATE ON SCHEMA public TO emdash_app;
```

These grants let the role create new objects. They do not change the owner of existing tables; use the [PostgreSQL ownership repair runbook](/deployment/core-migrations/#repair-mixed-postgresql-ownership) when an existing site has mixed owners.
EmDash uses PostgreSQL’s active `current_schema()`. It does not create a schema or set `search_path`, so verify the connection before deployment:
```sql
SELECT  current_database(),  session_user,  current_user,  current_schema(),  current_setting('search_path');
```

#### Optional: use a dedicated schema <a id="optional-use-a-dedicated-schema"></a>
[Section titled “Optional: use a dedicated schema”](#optional-use-a-dedicated-schema)

Use a dedicated schema when EmDash shares a database with another application or when you want its objects isolated from `public`. This is optional and is easiest to configure before the first EmDash setup. A database dedicated to EmDash does not need a separate schema.
Assuming the canonical `emdash_app` role already exists, create and select its schema with an administrative connection:
```sql
GRANT CONNECT ON DATABASE app TO emdash_app;CREATE SCHEMA emdash AUTHORIZATION emdash_app;ALTER ROLE emdash_app IN DATABASE app SET search_path = emdash;
```

This does not move an existing installation from `public` or repair mixed ownership. Existing sites should keep their current schema and use the [PostgreSQL ownership repair runbook](/deployment/core-migrations/#repair-mixed-postgresql-ownership) instead.
### Connection pooling <a id="connection-pooling"></a>
[Section titled “Connection pooling”](#connection-pooling)

The adapter uses `pg.Pool`. Tune pool size based on your deployment:
```js
database: postgres({  connectionString: process.env.DATABASE_URL,  pool: { min: 2, max: 20 },});
```

## Hyperdrive <a id="hyperdrive"></a>
[Section titled “Hyperdrive”](#hyperdrive)

Use the `hyperdrive()` adapter to run EmDash on **Cloudflare Workers** backed by an existing PostgreSQL — or Postgres-compatible (e.g. PlanetScale Postgres) — database. [Hyperdrive](https://developers.cloudflare.com/hyperdrive/) pools and accelerates the connection over Cloudflare’s network; EmDash’s PostgreSQL dialect runs the queries.
*astro.config.mjs*

```js
import { hyperdrive, r2 } from "@emdash-cms/cloudflare";
export default defineConfig({  integrations: [    emdash({      database: hyperdrive({ binding: "HYPERDRIVE" }),      storage: r2({ binding: "MEDIA" }),    }),  ],});
```

### Requirements <a id="requirements"></a>
[Section titled “Requirements”](#requirements)

- `` pg >= 8.16.3 `` installed in your site (`` pnpm add pg ``)
- `` compatibility_flags: ["nodejs_compat"] ``
- `` compatibility_date >= "2024-09-23" ``

### Setup <a id="setup"></a>
[Section titled “Setup”](#setup)

First [prepare the PostgreSQL role](#database-role-requirements). Then create the Hyperdrive configuration with that role’s connection string and add the binding to your Wrangler config:
*Terminal window*

```sh
wrangler hyperdrive create emdash-db \  --connection-string "postgres://user:password@host/db?sslmode=verify-full" \  --caching-disabled
```

- [wrangler.jsonc](#tab-panel-1-0)
- [wrangler.toml](#tab-panel-1-1)

```jsonc
{  "hyperdrive": [    {      "binding": "HYPERDRIVE",      "id": "<your-hyperdrive-id>"    }  ]}
```

```toml
[[hyperdrive]]binding = "HYPERDRIVE"id = "<your-hyperdrive-id>"
```

### Configuration <a id="configuration-4"></a>
[Section titled “Configuration”](#configuration-4)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`binding`"]
  c_0_1["`string`"]
  c_0_2["`'HYPERDRIVE'`"]
  c_0_3["Primary (caching-disabled) Hyperdrive binding name"]
  c_1_0["`cachedBinding`"]
  c_1_1["`string`"]
  c_1_2["—"]
  c_1_3["Optional caching-enabled binding for anonymous reads (see below)"]
  c_2_0["`preferUncachedAfterWriteMs`"]
  c_2_1["`number`"]
  c_2_2["`60000`\*"]
  c_2_3["After a content publish, prefer `binding` for this many ms on anonymous public reads (match Hyperdrive `max_age`)"]
  c_3_0["`migrationConnectionStringEnv`"]
  c_3_1["`string`"]
  c_3_2["`CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_`"]
  c_3_3["Environment variable containing the direct PostgreSQL origin URL for `` emdash migrate ``"]
  c_4_0["`max`"]
  c_4_1["`number`"]
  c_4_2["`5`"]
  c_4_3["Max size of the in-Worker connection pool to Hyperdrive"]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `binding` | `string` | `"HYPERDRIVE"` | Primary (caching-disabled) Hyperdrive binding name |
| `cachedBinding` | `string` | — | Optional caching-enabled binding for anonymous reads (see below) |
| `preferUncachedAfterWriteMs` | `number` | `60000`\* | After a content publish, prefer `binding` for this many ms on anonymous public reads (match Hyperdrive `max_age`) |
| `migrationConnectionStringEnv` | `string` | `CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_<BINDING>` | Environment variable containing the direct PostgreSQL origin URL for `` emdash migrate `` |
| `max` | `number` | `5` | Max size of the in-Worker connection pool to Hyperdrive |


\*Default `60000` applies only when `cachedBinding` is set; ignored otherwise.
### Serving anonymous reads from cache <a id="serving-anonymous-reads-from-cache"></a>
[Section titled “Serving anonymous reads from cache”](#serving-anonymous-reads-from-cache)

By default you disable Hyperdrive caching entirely, because the admin and writes need read-after-write consistency. But **anonymous public requests using `GET` or `HEAD`** can tolerate a short staleness window. If that trade-off is acceptable, run **two Hyperdrive configurations over the same database**: one with caching off (the primary `binding`) and one with caching on (`cachedBinding`). EmDash routes those anonymous public requests through the cache-enabled binding and every other request through the uncached primary.
*Terminal window*

```sh
# Primary — caching OFF (used by admin, auth'd requests, writes, migrations)wrangler hyperdrive create emdash-db \  --connection-string "postgres://user:password@host/db?sslmode=verify-full" \  --caching-disabled
# Cached — SAME database role and connection string, caching ONwrangler hyperdrive create emdash-db-cached \  --connection-string "postgres://user:password@host/db?sslmode=verify-full"
```

*wrangler.jsonc*

```jsonc
{  "hyperdrive": [    { "binding": "HYPERDRIVE", "id": "<caching-disabled-id>" },    { "binding": "HYPERDRIVE_CACHED", "id": "<caching-enabled-id>" }  ]}
```

*astro.config.mjs*

```js
database: hyperdrive({ binding: "HYPERDRIVE", cachedBinding: "HYPERDRIVE_CACHED" });
```

This is the [two-configuration pattern](https://developers.cloudflare.com/hyperdrive/configuration/query-caching/#disable-caching) Cloudflare documents for caching. EmDash decides which binding to use per request:
- **Anonymous reads of public-site paths** (`GET`/`HEAD`, no session, not under `/_emdash`) → cache-enabled `cachedBinding`, **except** for a short window after a content publish (default 60s; set `preferUncachedAfterWriteMs` to your Hyperdrive `max_age`) when EmDash prefers the uncached `binding` so a rebuild cannot reseed edge/object caches from still-stale Hyperdrive results.
- **Authenticated requests** (editors, authors) → uncached `binding`.
- **Mutation requests** (`POST`, `PUT`, `PATCH`, `DELETE`, including anonymous ones) → uncached `binding`.
- **Any request under `/_emdash`** (admin, setup, auth, internal APIs), even an anonymous `GET` → uncached `binding`.
- **Runtime migrations and cold-start** → always the primary `binding`.
- **Deployment-managed migrations** → connect directly to the PostgreSQL origin using `migrationConnectionStringEnv`; they never use either Hyperdrive binding.

#### Optional: use a separate cached role <a id="optional-use-a-separate-cached-role"></a>
[Section titled “Optional: use a separate cached role”](#optional-use-a-separate-cached-role)

Migrations, setup, authenticated requests, and explicit write requests always use the primary `binding`. A separate role for `cachedBinding` does not need schema ownership or `CREATE`, but it needs `CONNECT`, schema `USAGE`, and `SELECT` on every table used by the public site.
Anonymous public `GET` and `HEAD` requests can also record redirect hits and 404s. To preserve those features, the cached role additionally needs `UPDATE` on `_emdash_redirects` and `SELECT`, `INSERT`, `UPDATE`, and `DELETE` on `_emdash_404_log`. Plugins or application code that writes during a public `GET` or `HEAD` may require more. Use the same role for both bindings unless you have tested the site with a restricted cached role.
Add the cached role after EmDash has completed its initial migrations. The examples below use the optional `emdash` schema; substitute your active schema, such as `public`. Create the login and database settings with your provider’s administrative role:
```sql
CREATE ROLE emdash_cached LOGIN PASSWORD 'replace-with-a-secret';GRANT CONNECT ON DATABASE app TO emdash_cached;ALTER ROLE emdash_cached IN DATABASE app SET search_path = emdash;
```

Then connect as `emdash_app`, the schema and table owner, to grant access to existing and future tables:
```sql
GRANT USAGE ON SCHEMA emdash TO emdash_cached;GRANT SELECT ON ALL TABLES IN SCHEMA emdash TO emdash_cached;GRANT UPDATE ON emdash._emdash_redirects TO emdash_cached;GRANT SELECT, INSERT, UPDATE, DELETE ON emdash._emdash_404_log TO emdash_cached;
ALTER DEFAULT PRIVILEGES IN SCHEMA emdash  GRANT SELECT ON TABLES TO emdash_cached;
```

Connect with both roles and verify they report the same `current_database()` and `current_schema()` before enabling `cachedBinding`. On a shared schema, `` GRANT SELECT ON ALL TABLES `` also exposes unrelated tables. Grant access to individual EmDash tables instead, and update those grants when collections or other schema objects are added.
## Core migrations <a id="core-migrations"></a>
[Section titled “Core migrations”](#core-migrations)

EmDash runs core migrations automatically by default for every supported dialect. Astro build and sync also emit a validated, secret-free `.emdash/migrations.json`, which `` emdash migrate `` can apply before deployment. SQLite, libSQL, PostgreSQL, D1, and the direct PostgreSQL origin behind Hyperdrive have deployment executors.
See [Manage Core Database Migrations](/deployment/core-migrations/) for target credentials, CI serialization, `auto`/`check`/`manual` runtime policy, and recovery from unknown records or ambiguous D1 writes.
For PostgreSQL, runtime migrations run through the configured connection; Hyperdrive runtime migrations always use its primary binding. Deployment-managed Hyperdrive migrations connect directly to the PostgreSQL origin. Core migrations may create tables, indexes, and functions, alter or drop columns and constraints, and update existing rows. A role that can connect and modify rows but does not own the existing EmDash objects is not sufficient. The setup wizard cannot repair missing database privileges because runtime migrations run before setup.
Until the setup wizard has been completed, EmDash also applies the schema and structure of a seed file once, on the first request. Sample content from the seed is applied only when an administrator chooses it in the setup wizard. The seed is read from `.emdash/seed.json`, the path in `package.json#emdash.seed`, or `seed/seed.json` — whichever is found first — and inlined into the build at compile time. If none is present, a built-in default seed is used. Subsequent boots against an existing database leave its content alone.
## Use separate databases for separate environments <a id="use-separate-databases-for-separate-environments"></a>
[Section titled “Use separate databases for separate environments”](#use-separate-databases-for-separate-environments)

Give development, preview, staging, and production their own database. A preview deployment pointed at production can run core migrations or destructive content-model commands against live data.
For Cloudflare, define each D1 or Hyperdrive binding under the matching Wrangler environment and pass `--env` to Wrangler commands. For Node.js, inject a different database URL into each runtime environment. Keep credentials in runtime secrets, not in `astro.config.mjs`.