---
title: Command reference - Polar
source_url: https://polar.sh/docs/integrate/cli/reference
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:00.972866Z'
content_hash: 8ac87b47d86a23a687e8247a85f125256c80f5973155c2b338288670b22dd826
breadcrumbs: []
parent: null
order: 30
license: null
---

CLI

# Command reference <a id="page-title"></a>

Every command, argument and flag of the Polar CLI
Each command has its own page. Run any command with `--help` to see the same information in your terminal.
```bash
polar <subcommand> [flags]
```

## CLI commands <a id="cli-commands"></a>

- [`polar auth`](/docs/integrate/cli/reference/auth) Manage your Polar sessions and active organization
- [`polar agent`](/docs/integrate/cli/reference/agent) Set up coding agents to build with Polar
- [`polar config`](/docs/integrate/cli/reference/config) Manage your billing configuration
- [`polar docs`](/docs/integrate/cli/reference/docs) Search and read the Polar documentation from the terminal
- [`polar webhook`](/docs/integrate/cli/reference/webhook) Test webhooks against your local server
- [`polar update`](/docs/integrate/cli/reference/update) Update the CLI to the latest release. With —plugins, also update the Polar plugins and skills in your coding agents

## API resources <a id="api-resources"></a>

- [`polar benefit_grants`](/docs/integrate/cli/reference/benefit_grants)
- [`polar benefits`](/docs/integrate/cli/reference/benefits)
- [`polar checkout_links`](/docs/integrate/cli/reference/checkout_links)
- [`polar checkouts`](/docs/integrate/cli/reference/checkouts)
- [`polar custom_fields`](/docs/integrate/cli/reference/custom_fields)
- [`polar customer_meters`](/docs/integrate/cli/reference/customer_meters)
- [`polar customer_seats`](/docs/integrate/cli/reference/customer_seats)
- [`polar customers`](/docs/integrate/cli/reference/customers)
- [`polar discounts`](/docs/integrate/cli/reference/discounts)
- [`polar event_types`](/docs/integrate/cli/reference/event_types)
- [`polar events`](/docs/integrate/cli/reference/events)
- [`polar files`](/docs/integrate/cli/reference/files)
- [`polar license_keys`](/docs/integrate/cli/reference/license_keys)
- [`polar meters`](/docs/integrate/cli/reference/meters)
- [`polar metrics`](/docs/integrate/cli/reference/metrics)
- [`polar orders`](/docs/integrate/cli/reference/orders)
- [`polar organization_domains`](/docs/integrate/cli/reference/organization_domains)
- [`polar organizations`](/docs/integrate/cli/reference/organizations)
- [`polar payments`](/docs/integrate/cli/reference/payments)
- [`polar products`](/docs/integrate/cli/reference/products)
- [`polar refunds`](/docs/integrate/cli/reference/refunds)
- [`polar subscriptions`](/docs/integrate/cli/reference/subscriptions)
- [`polar webhooks`](/docs/integrate/cli/reference/webhooks)

## Global flags <a id="global-flags"></a>
These flags work with every command.

| Flag | Type | Description |
|---|---|---|
| `--help`, `-h` | `boolean` | Show help information |
| `--version`, `-v` | `boolean` | Show version information |
| `--completions` | `<bash\|zsh\|fish\|powershell\|sh\|pwsh>` | Print shell completion script (choices: bash, zsh, fish, powershell, sh, pwsh) |
| `--log-level` | `<all\|trace\|debug\|info\|warn\|warning\|error\|fatal\|none>` | Sets the minimum log level (choices: all, trace, debug, info, warn, warning, error, fatal, none) |
| `--json` | `boolean` | Print the result as JSON |

## Environment variables <a id="environment-variables"></a>
The CLI reads these from your environment.

| Variable | Description |
|---|---|
| `POLAR_ACCESS_TOKEN` | Use this token instead of polar auth login: an organization access token, or an OAuth or agent access token |
| `POLAR_ENVIRONMENT` | Environment of POLAR\_ACCESS\_TOKEN: sandbox or production. Defaults to production |
| `POLAR_CLI_TELEMETRY_OPTOUT` | Set to 1 to turn off anonymous telemetry. DO\_NOT\_TRACK=1 works too |
