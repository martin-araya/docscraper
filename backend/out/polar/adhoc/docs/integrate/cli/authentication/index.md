---
title: Authentication - Polar
source_url: https://polar.sh/docs/integrate/cli/authentication
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:24.072154Z'
content_hash: b4223788ffb7ef50f500ac57cb6b2065d28cdd2bb6ce4aebe70d01a02c9ab3a3
breadcrumbs: []
parent: null
order: 26
license: null
---

CLI

# Authentication <a id="page-title"></a>

Sign in to Polar from the CLI, choose the organization you work on, create access tokens for your app and authenticate in CI.
The CLI signs in through your browser with OAuth. Sessions are stored in your
operating system’s keychain, one per environment, so you can be signed in to
sandbox and production at the same time.
## Signing in <a id="signing-in"></a>
Every login targets one environment. Pass the environment as a flag, or run the
command without one in a terminal and the CLI will ask:

<!-- tab: Sandbox -->

```bash
polar auth login --sandbox
```
<!-- tab: Production -->

```bash
polar auth login --production
```
Your browser opens on Polar’s authorization page. Approve the request and
return to the terminal. If a session already exists for that environment, the
CLI keeps it and tells you how to replace it with `--new-session`.
After signing in, the CLI lists every organization you can access across the
environments you are signed in to and asks which one to make active.

## The active organization <a id="the-active-organization"></a>
Commands that act on an organization, such as `polar webhook listen`, use the active
organization. Its environment comes with it: choosing a sandbox organization
means the CLI talks to sandbox, choosing a production organization means it
talks to production. There is no separate environment switch.
Terminal

```bash
polar auth org
```
Shows the same organization picker as login, so you can switch at any time.
Terminal

```bash
polar auth org acme
```
Switches to an organization by slug or ID without the picker, for scripts and
coding agents.
Terminal

```bash
polar auth whoami
```
Prints which environments you are signed in to and the active organization.
Terminal

```bash
polar auth list
```
Lists every organization you can access, grouped by environment, with the
active one marked.
To use a different organization for a single command without changing the
active one, pass its ID or slug with `--org`. Every command that acts on an
organization accepts it:
Terminal

```bash
polar webhook listen http://localhost:3000/webhooks --org <organization-id>
```

## Create an access token for your app <a id="create-an-access-token-for-your-app"></a>
Your application needs an [organization access token](/docs/integrate/oat) to call the API.
`polar auth token` creates one for the active organization and prints it:
Terminal

```bash
echo "POLAR_ACCESS_TOKEN=$(polar auth token)" >> .env.local
```
The CLI opens the dashboard on a token page for the active organization, named after the
current directory. Choose the scopes and expiration, click **Create and send to CLI**, and
the token arrives in your terminal. Preselect scopes with `--scope`, repeated:
Terminal

```bash
polar auth token --scope products:read --scope checkouts:write | gh secret set POLAR_ACCESS_TOKEN
```
The token belongs to the active organization’s environment. A sandbox token only works
against `https://sandbox-api.polar.sh`.
Tokens created this way show up with the rest in **Settings → Access Tokens** in the
dashboard, where you can also create or revoke them. See
[Organization access tokens](/docs/integrate/oat).

## Signing out <a id="signing-out"></a>
Log out of one environment or all of them:
Terminal

```bash
polar auth logout --production
polar auth logout --all
```
Run it without a flag in a terminal to pick from your sessions. Logging out
removes the session from your keychain and clears the active organization if it
belonged to that environment.

## CI and headless use <a id="ci-and-headless-use"></a>
On machines without a browser or keychain, and for coding agents, authenticate
with an access token instead of a session: an
[organization access token](/docs/integrate/oat), or an OAuth or agent access token.
Terminal

```bash
export POLAR_ACCESS_TOKEN=polar_oat_...
export POLAR_ENVIRONMENT=sandbox
polar webhook listen http://localhost:3000/webhooks
```
`POLAR_ENVIRONMENT` selects the environment the token belongs to and defaults
to `production`. An organization access token belongs to one organization, so
commands use that organization.

> [!NOTE]
> While `POLAR_ACCESS_TOKEN` is set, saved sessions are ignored and `polar auth     login` and `polar auth org` refuse to run. Unset it to go back to your
browser session.

## Where things are stored <a id="where-things-are-stored"></a>

- Sessions live in the operating system keychain under the service name
`polar-cli`, with one entry per environment.
- The active organization is saved in `~/.config/polar-cli/config.json`, or
`$XDG_CONFIG_HOME/polar-cli/config.json` when that variable is set.
