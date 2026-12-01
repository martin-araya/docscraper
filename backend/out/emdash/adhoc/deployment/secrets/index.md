---
title: Manage secrets and keys | EmDash
source_url: https://docs.emdashcms.com/deployment/secrets
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.182453Z'
content_hash: 93f2fcea0c24fe58cd0ef5731e63163ee6ad6166bccd20f952568d68b02f0126
breadcrumbs: []
parent: null
order: 20
license: null
---

# Manage secrets and keys <a id="_top"></a>

Use this inventory to decide which values belong in the runtime environment, which are generated into the database, and which are stored by plugins. Each section states how rotation affects a running site.
On Node.js, put runtime secrets in the hosting platform’s secret manager so they enter `process.env` when the process starts. For a Worker, use `` wrangler secret put ``. Do not put secret values in `astro.config.mjs`, `wrangler.jsonc`, or `import.meta.env`; Vite can embed build-time values in the server bundle.
## Overview <a id="overview"></a>
[Section titled “Overview”](#overview)

```mermaid
block-beta
columns 4
  h_0["<b>Secret</b>"]
  h_1["<b>Source</b>"]
  h_2["<b>Stored in</b>"]
  h_3["<b>Lost key impact</b>"]
  c_0_0["`EMDASH_ENCRYPTION_KEY`"]
  c_0_1["Operator (`` emdash secrets generate ``)"]
  c_0_2["Environment / Worker secret only"]
  c_0_3["Encrypted plugin settings cannot be read until the matching key is restored"]
  c_1_0["Preview secret"]
  c_1_1["Auto-generated (env override)"]
  c_1_2["`options` table (`emdash:preview_secret`)"]
  c_1_3["Outstanding preview links stop working; new ones are fine"]
  c_2_0["IP salt"]
  c_2_1["Auto-generated (env override)"]
  c_2_2["`options` table (`emdash:ip_salt`)"]
  c_2_3["Past comment rate-limit continuity resets"]
  c_3_0["Session & API tokens"]
  c_3_1["Generated per session/token"]
  c_3_2["Session store / database (hashes only)"]
  c_3_3["Nothing — plaintext is never stored"]
  c_4_0["OAuth provider credentials"]
  c_4_1["You (Google, GitHub, or Microsoft Entra console)"]
  c_4_2["Environment"]
  c_4_3["Sign-in via that provider stops until replaced"]
  c_5_0["Turnstile secret"]
  c_5_1["You (Cloudflare dashboard)"]
  c_5_2["Environment"]
  c_5_3["Comment CAPTCHA verification fails"]
  c_6_0["S3 credentials"]
  c_6_1["You (storage provider)"]
  c_6_2["Runtime environment"]
  c_6_3["Media upload/download fails until replaced"]
  c_7_0["Plugin secrets"]
  c_7_1["You (admin settings UI)"]
  c_7_2["Encrypted database setting"]
  c_7_3["Restore the matching encryption key or re-enter the value"]
  c_8_0["CLI credentials"]
  c_8_1["`` emdash login `` device flow"]
  c_8_2["`~/.config/emdash/auth.json` (mode 0600)"]
  c_8_3["Run the device flow again"]
  c_9_0["Registry CLI credentials"]
  c_9_1["`emdash-plugin` atproto OAuth"]
  c_9_2["`~/.emdash/oauth/`, `~/.emdash/credentials.json` (mode 0600)"]
  c_9_3["Log in again; identity lives at your PDS"]
```

| Secret | Source | Stored in | Lost key impact |
|---|---|---|---|
| [`EMDASH_ENCRYPTION_KEY`](#the-encryption-key) | Operator (`` emdash secrets generate ``) | Environment / Worker secret only | Encrypted plugin settings cannot be read until the matching key is restored |
| [Preview secret](#preview-secret) | Auto-generated (env override) | `options` table (`emdash:preview_secret`) | Outstanding preview links stop working; new ones are fine |
| [IP salt](#ip-salt) | Auto-generated (env override) | `options` table (`emdash:ip_salt`) | Past comment rate-limit continuity resets |
| [Session & API tokens](#session-and-api-tokens) | Generated per session/token | Session store / database (hashes only) | Nothing — plaintext is never stored |
| [OAuth provider credentials](#user-provided-service-credentials) | You (Google, GitHub, or Microsoft Entra console) | Environment | Sign-in via that provider stops until replaced |
| [Turnstile secret](#user-provided-service-credentials) | You (Cloudflare dashboard) | Environment | Comment CAPTCHA verification fails |
| [S3 credentials](#user-provided-service-credentials) | You (storage provider) | Runtime environment | Media upload/download fails until replaced |
| [Plugin secrets](#plugin-secrets) | You (admin settings UI) | Encrypted database setting | Restore the matching encryption key or re-enter the value |
| [CLI credentials](#cli-credentials) | `` emdash login `` device flow | `~/.config/emdash/auth.json` (mode 0600) | Run the device flow again |
| [Registry CLI credentials](#plugin-registry-cli-credentials) | `emdash-plugin` atproto OAuth | `~/.emdash/oauth/`, `~/.emdash/credentials.json` (mode 0600) | Log in again; identity lives at your PDS |


## The encryption key <a id="the-encryption-key"></a>
[Section titled “The encryption key”](#the-encryption-key)

`EMDASH_ENCRYPTION_KEY` encrypts plugin settings declared with `` type: "secret" ``. EmDash uses AES-GCM with the plugin ID and setting key as authenticated data. A malformed value produces an operator-facing startup message, and operations that need encrypted plugin settings fail closed. Unrelated site requests continue to work.
The following command generates a correctly formatted value. Store it in the runtime environment
or as a Worker secret if your deployment uses this variable.
*Terminal window*

```bash
npx emdash secrets generate# emdash_enc_v1_<43 base64url chars>
# Cloudflare:wrangler secret put EMDASH_ENCRYPTION_KEY
```

The format is `emdash_enc_v1_` followed by 32 random bytes as unpadded base64url. The value is operator-provided and is not stored in the database. Keep it in a secret manager and in a separate recovery backup.
To rotate the key, prepend a new value and retain the old value after a comma:
*Runtime secret*

```text
EMDASH_ENCRYPTION_KEY=emdash_enc_v1_<new-key>,emdash_enc_v1_<old-key>
```

EmDash encrypts new and re-saved values with the first key. It uses the stored `kid` fingerprint to select an older key for reads. Re-save every plugin secret before removing the old key, then verify those integrations from a deployment that contains only the new key. EmDash does not currently report which key IDs remain in use, so keep an inventory of the credentials you resave and do not remove an old key until each integration has passed that verification.
## Generated site secrets <a id="generated-site-secrets"></a>
[Section titled “Generated site secrets”](#generated-site-secrets)

Two secrets are generated automatically on first use and persisted in the `options` table, so they are stable across requests, deployments, and isolates. Generation is atomic — concurrent cold starts converge on one value.
### Preview secret <a id="preview-secret"></a>
[Section titled “Preview secret”](#preview-secret)

Signs preview URLs (HMAC). Stored as `emdash:preview_secret`; 32 random bytes, base64url.
- **Override:** set `EMDASH_PREVIEW_SECRET` (legacy alias: `PREVIEW_SECRET`) if you need the same secret across multiple processes or want to pin it for audit reasons. The environment always wins over the stored value.
- **Rotation:** delete the `emdash:preview_secret` row (or change the env var) and redeploy. Impact: previously issued preview links stop validating. Nothing else breaks — a fresh secret is generated (or read from the env) on the next preview request.
- **If lost:** nothing is unrecoverable. Preview links are short-lived by design.

See the [preview guide](/guides/preview/) for how preview URLs are built and verified.
### IP salt <a id="ip-salt"></a>
[Section titled “IP salt”](#ip-salt)

Salts the SHA-256 hash of commenter IP addresses (`ip_hash` on comments) used for comment rate limiting. Stored as `emdash:ip_salt`. Site-specific, so hashes are not correlatable across EmDash installs.
- **Override:** set `EMDASH_IP_SALT`. For backward compatibility, `EMDASH_AUTH_SECRET` / `AUTH_SECRET` are also consulted — installs that historically derived the salt from those keep stable hashes.
- **Rotation:** change the env var or delete the `emdash:ip_salt` row, then redeploy. Impact: new comment submissions hash to different values, so rate-limit counting restarts for everyone. Existing comments and their stored hashes are untouched.
- **If lost:** no data loss. Only rate-limit continuity resets.

## Session and API tokens <a id="session-and-api-tokens"></a>
[Section titled “Session and API tokens”](#session-and-api-tokens)

- **Sessions** use Astro’s session store (Workers KV on Cloudflare, filesystem on Node). Adapters that do not configure a store, such as Vercel, need a [session driver](https://docs.astro.build/en/guides/sessions/#configuring-sessions) in `astro.config.mjs`; without one, sign-in fails with an error explaining that a session driver is required. The cookie carries an opaque session ID; there is no signing secret to manage. Sign out to end a session, or clear the session store (e.g. the KV namespace) to force everyone to sign in again.
- **API tokens** (`ec_pat_`, `ec_oat_`, `ec_ort_` prefixes) are opaque 256-bit random values; **only their SHA-256 hash is stored**. The plaintext is shown once at creation. Rotate by revoking and re-creating in the admin.
- **Invite, magic-link, and recovery tokens** are single-purpose, stored as SHA-256 hashes in `auth_tokens`, and time-limited (invites 7 days, magic links 15 minutes).

There is nothing to back up or rotate proactively: a database leak exposes only hashes, and every token can be revoked or reissued from the admin.
## User-provided service credentials <a id="user-provided-service-credentials"></a>
[Section titled “User-provided service credentials”](#user-provided-service-credentials)

Credentials for external services are read from the environment and never written to the database. Rotate them at the provider, update the variable, redeploy.
```mermaid
block-beta
columns 2
  h_0["<b>Service</b>"]
  h_1["<b>Variables</b>"]
  c_0_0["Google sign-in"]
  c_0_1["`EMDASH_OAUTH_GOOGLE_CLIENT_ID`, `EMDASH_OAUTH_GOOGLE_CLIENT_SECRET` (or unprefixed aliases)"]
  c_1_0["GitHub sign-in"]
  c_1_1["`EMDASH_OAUTH_GITHUB_CLIENT_ID`, `EMDASH_OAUTH_GITHUB_CLIENT_SECRET` (or unprefixed aliases)"]
  c_2_0["Microsoft sign-in"]
  c_2_1["`EMDASH_OAUTH_MICROSOFT_CLIENT_ID`, `EMDASH_OAUTH_MICROSOFT_CLIENT_SECRET`, `EMDASH_OAUTH_MICROSOFT_TENANT_ID` (or un..."]
  c_3_0["Turnstile (comments)"]
  c_3_1["`EMDASH_TURNSTILE_SECRET_KEY` (or `TURNSTILE_SECRET_KEY`)"]
  c_4_0["SMTP email"]
  c_4_1["`EMAIL_SMTP_HOST`, `EMAIL_SMTP_USER`, `EMAIL_SMTP_PASS` (see Email Setup)"]
  c_5_0["S3-compatible storage"]
  c_5_1["`S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`, `S3_ENDPOINT`, `S3_BUCKET`, `S3_REGION`"]
```

| Service | Variables |
|---|---|
| Google sign-in | `EMDASH_OAUTH_GOOGLE_CLIENT_ID`, `EMDASH_OAUTH_GOOGLE_CLIENT_SECRET` (or unprefixed aliases) |
| GitHub sign-in | `EMDASH_OAUTH_GITHUB_CLIENT_ID`, `EMDASH_OAUTH_GITHUB_CLIENT_SECRET` (or unprefixed aliases) |
| Microsoft sign-in | `EMDASH_OAUTH_MICROSOFT_CLIENT_ID`, `EMDASH_OAUTH_MICROSOFT_CLIENT_SECRET`, `EMDASH_OAUTH_MICROSOFT_TENANT_ID` (or unprefixed aliases) |
| Turnstile (comments) | `EMDASH_TURNSTILE_SECRET_KEY` (or `TURNSTILE_SECRET_KEY`) |
| SMTP email | `EMAIL_SMTP_HOST`, `EMAIL_SMTP_USER`, `EMAIL_SMTP_PASS` (see [Email Setup](/guides/email/#production-built-in-smtp-transport)) |
| S3-compatible storage | `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`, `S3_ENDPOINT`, `S3_BUCKET`, `S3_REGION` |


On Cloudflare, set these with `` wrangler secret put ``; for local development, put them in `.env`. Wrangler reads either `.dev.vars` or `.env`, not both, and `.dev.vars` takes precedence when present. R2 through a binding needs no access-key variables because the binding grants runtime access. See [media storage](/deployment/storage/).
On Node, EmDash reads the Turnstile secret key and OAuth provider credentials (`EMDASH_OAUTH_*` and provider `*_CLIENT_ID`, `*_CLIENT_SECRET` and `*_TENANT_ID` values) from the server’s process environment when a request arrives, and the built server does not load `.env` into it. Set them in your host’s environment or start the built server with `` node --env-file=.env ./dist/server/entry.mjs ``. For local development, export the Turnstile key in the shell that runs `` astro dev ``; `` astro dev `` also falls back to OAuth credentials from `.env`.
## Plugin secrets <a id="plugin-secrets"></a>
[Section titled “Plugin secrets”](#plugin-secrets)

Settings a plugin declares with `` type: "secret" `` (API keys for email providers, form CAPTCHAs, etc.) are entered in the admin UI and encrypted in the `options` table under `plugin:<id>:settings:<key>`. The admin receives only whether a secret is set, even when the matching encryption key is unavailable, so an administrator can replace an unreadable credential. Plugin code reads the plaintext through `ctx.settings` inside its isolated runtime. Values stored outside a declared settings schema, including arbitrary plugin KV and state entries, do not use this encryption path.
- **Credential rotation:** rotate the credential at the provider and paste the new value into the plugin’s settings page. The save writes a new encrypted envelope.
- **Plaintext migration:** secrets stored by an earlier EmDash release remain readable. Save each value again to encrypt it.
- **If the encryption key is lost:** restore the matching `EMDASH_ENCRYPTION_KEY` from the separate key backup. If no copy exists, replace every affected credential at its provider and enter the replacements after configuring a new encryption key.

## CLI credentials <a id="cli-credentials"></a>
[Section titled “CLI credentials”](#cli-credentials)

The `emdash` CLI stores site tokens in `~/.config/emdash/auth.json` (respecting `XDG_CONFIG_HOME`) with owner-only permissions (`0600`). `` emdash login `` authenticates against your EmDash instance via an OAuth device flow and stores the token keyed by instance URL. `` emdash logout `` removes it; per invocation, `--token` or `EMDASH_TOKEN` overrides the stored token.
Losing the file is harmless: run `` emdash login `` again.
## Plugin registry CLI credentials <a id="plugin-registry-cli-credentials"></a>
[Section titled “Plugin registry CLI credentials”](#plugin-registry-cli-credentials)

The separate `emdash-plugin` CLI (package `@emdash-cms/plugin-cli`) targets the experimental **AT Protocol registry**. Publishing there is tied to your AT Protocol identity (your publisher DID) — the site itself holds no publishing credentials, and installs verify artifacts against checksums from release records attributed to that DID.
- It authenticates via atproto OAuth. The OAuth session/state blobs live in `~/.emdash/oauth/`, and the publisher identity (DID, handle, PDS) is cached in `~/.emdash/credentials.json`; both are written with owner-only permissions.
- In CI, provide identity via `EMDASH_PUBLISHER_DID`, `EMDASH_PUBLISHER_HANDLE`, and `EMDASH_PUBLISHER_PDS`; `EMDASH_REGISTRY_URL` overrides the registry host. Automated `publish` from CI still needs the OAuth session files in `~/.emdash/oauth/` on the runner — the env vars alone do not carry the OAuth session.
- Rotating or revoking publishing access happens at your AT Protocol account (e.g. app passwords), not in EmDash. See [Atmosphere auth](/guides/atmosphere-auth/).

## Rotation quick reference <a id="rotation-quick-reference"></a>
[Section titled “Rotation quick reference”](#rotation-quick-reference)

```mermaid
block-beta
columns 2
  h_0["<b>I want to…</b>"]
  h_1["<b>Do this</b>"]
  c_0_0["Rotate plugin-setting encryption"]
  c_0_1["Prepend the new key, re-save plugin secrets, then remove the old key"]
  c_1_0["Invalidate all preview links"]
  c_1_1["Delete the `emdash:preview_secret` row (or change the env override), redeploy"]
  c_2_0["Reset comment rate-limit hashing"]
  c_2_1["Change `EMDASH_IP_SALT` (or delete the `emdash:ip_salt` option row), redeploy"]
  c_3_0["Revoke a leaked API token"]
  c_3_1["Admin → Users → API tokens → revoke, then create a replacement"]
  c_4_0["Kill all sessions"]
  c_4_1["Clear the session store (Workers KV namespace / session directory)"]
  c_5_0["Replace a provider credential"]
  c_5_1["Rotate at the provider, update the env var, redeploy"]
  c_6_0["Replace a plugin API key"]
  c_6_1["Rotate at the provider, re-enter in the plugin’s admin settings"]
```

| I want to… | Do this |
|---|---|
| Rotate plugin-setting encryption | Prepend the new key, re-save plugin secrets, then remove the old key |
| Invalidate all preview links | Delete the `emdash:preview_secret` row (or change the env override), redeploy |
| Reset comment rate-limit hashing | Change `EMDASH_IP_SALT` (or delete the `emdash:ip_salt` option row), redeploy |
| Revoke a leaked API token | Admin → Users → API tokens → revoke, then create a replacement |
| Kill all sessions | Clear the session store (Workers KV namespace / session directory) |
| Replace a provider credential | Rotate at the provider, update the env var, redeploy |
| Replace a plugin API key | Rotate at the provider, re-enter in the plugin’s admin settings |
