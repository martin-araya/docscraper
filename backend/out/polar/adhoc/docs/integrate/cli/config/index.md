---
title: Billing config - Polar
source_url: https://polar.sh/docs/integrate/cli/config
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:16.309943Z'
content_hash: 94609e6cd89bf46a82496548afbf9e383658467e42ddf5b1a6d6a5412570d157
breadcrumbs: []
parent: null
order: 28
license: null
---

CLI

# Billing config <a id="page-title"></a>

Create, write, check, draft and publish a Pricing as Code billing config with the polar config commands.
A **billing config** is the file behind [Pricing as Code](/docs/features/pricing-as-code/overview): it declares your organization’s meters, benefits and products in your repository. This page covers the `polar config` commands that create, check, draft and publish it. Read the [overview](/docs/features/pricing-as-code/overview) for what Pricing as Code changes for your organization, and [Versioning](/docs/features/pricing-as-code/versioning) for how drafts, versions and existing customers work.
| File | For |
|---|---|
| `polar.config.ts` | JavaScript and TypeScript projects |
| `polar.config.json` | Every other project: Python, Go, Ruby, PHP and so on |

## Create the config <a id="create-the-config"></a>
Install the [Polar CLI](/docs/integrate/cli/introduction#installation), sign in to your [sandbox](/docs/integrate/sandbox) organization and run `init`:
Terminal

```bash
polar auth login --sandbox
polar config init
```

> [!NOTE]
> `init` turns Pricing as Code on, which makes the dashboard and the API read-only for products, benefits, meters and custom fields, so read [Before you adopt](/docs/features/pricing-as-code/overview#before-you-adopt) first. You can undo it with `polar config disable` until a publish replaces your live catalog. That’s your first `polar config publish` if your organization already had a catalog when you ran `init`, or your second if it started from scratch.
`init` writes the file from your current catalog. A new organization starts from scratch.

- **Format:** TypeScript in a project with a `package.json`, for which `init` also installs `@polar-sh/config`, and JSON otherwise. Pass `--format ts` or `--format json` to choose.
- **External IDs:** `init` suggests an external ID for each existing resource that doesn’t have one, and asks you to confirm it.
- **Skipped resources:** `init` lists anything it left out of the file, and those stay on Polar as they are.

## Write the config <a id="write-the-config"></a>

| Section | What it holds |
|---|---|
| Events | TypeScript only. The events your app sends, with a schema for each, so meters are type-checked against them |
| Meters | What usage to measure: a filter on your events and an aggregation |
| Benefits | Feature flags, meter credits, Slack channels, license keys and custom benefits |
| Products | Fixed, free, seat-based, unit-based and metered prices, flat or tiered, in one or more currencies. Recurring or one-time, with an optional trial |
| Custom fields | The questions checkout asks: text, number, date, checkbox and select |
| Settings | Organization-wide settings. See [Organization settings](#organization-settings) |
A config holds at most 100 meters, 100 benefits, 100 products and 100 custom fields. For what can’t be in a config yet, see [Before you adopt](/docs/features/pricing-as-code/overview#before-you-adopt).
The examples below are small. For every option, read the types of `@polar-sh/config`, or with a JSON config let `polar config validate` tell you which field is wrong and which values it accepts.

<!-- tab: TypeScript -->

```javascript
import { defineConfig, eq, eur, perThousand, usd } from '@polar-sh/config'

export default defineConfig({
  meters: ({ meter }) => ({
    api_calls: meter('API calls').where(eq('name', 'api_call')).count(),
  }),
  benefits: ({ flag, credits }) => ({
    priority_support: flag('Priority support'),
    included_calls: credits('Included API calls').meter('api_calls').units(1000),
  }),
  products: ({ product, free, fixed, meter }) => ({
    free: product('Free').prices(free()).recurring('monthly'),
    pro: product('Pro')
      .prices(
        fixed().amount(usd(29), eur(27)),
        meter('api_calls')
          .flat()
          .amount(perThousand(usd(2)), perThousand(eur(1.9))),
      )
      .recurring('monthly')
      .grants(['priority_support', 'included_calls']),
  }),
})
```
<!-- tab: JSON -->

```json
{
  "meters": [
    {
      "external_id": "api_calls",
      "name": "API calls",
      "filter": {
        "conjunction": "and",
        "clauses": [{ "property": "name", "operator": "eq", "value": "api_call" }]
      },
      "aggregation": { "func": "count" }
    }
  ],
  "benefits": [
    {
      "external_id": "priority_support",
      "description": "Priority support",
      "type": "feature_flag"
    },
    {
      "external_id": "included_calls",
      "description": "1,000 API calls a month",
      "type": "meter_credit",
      "properties": { "meter": "api_calls", "units": 1000, "rollover": false }
    }
  ],
  "products": [
    {
      "external_id": "free",
      "name": "Free",
      "recurring_interval": "month",
      "prices": [{ "amount_type": "fixed", "price_currency": "usd", "price_amount": 0 }],
      "benefits": []
    },
    {
      "external_id": "pro",
      "name": "Pro",
      "recurring_interval": "month",
      "prices": [
        { "amount_type": "fixed", "price_currency": "usd", "price_amount": 2900 },
        { "amount_type": "metered_unit", "price_currency": "usd", "meter": "api_calls", "unit_amount": "0.2" }
      ],
      "benefits": ["priority_support", "included_calls"]
    }
  ]
}
```
Three rules hold in both formats:

- **Never rename an external ID.** Changing it removes the old resource and creates a new one, so change the name when you want customers to see something different.
- **A section you leave out is left alone**, so a file without `meters` doesn’t touch your meters.
- **A section you include is complete.** A product missing from `products` is left out of the next catalog version, and an empty list takes every product off sale. `validate` lists each one as removed, but nothing is deleted and customers keep what they have.

### Organization settings <a id="organization-settings"></a>
An optional `settings` section holds organization-wide settings: payments, subscriptions, the Customer Portal and customer notifications. Keys are camelCase in TypeScript and snake\_case in JSON.
**One trade-off:** a file with `settings` describes every setting, so any setting it leaves out goes back to its default, and `validate` shows that reset as a change. Leave the section out entirely to keep your settings as they are.

## Check, draft and publish <a id="check-draft-and-publish"></a>
1

Check what would change
Terminal
```bash
polar config validate
```
`validate` lists every entry as created, updated, unchanged or removed, with the old and new value of each changed field. It also reports errors and warnings with their location in the file.
2

Save the draft
Terminal
```bash
polar config draft
```
`draft` shows the same plan, asks you to confirm, then saves the file to the draft catalog. Nothing a customer sees changes.
3

Publish
Terminal
```bash
polar config publish
```
`publish` makes the draft the live catalog and needs the owner or admin role.
If you edit the file after drafting, run `draft` again before you publish. `publish` warns you when the file has changes the draft doesn’t. You can name the version with `--name` on either command. Existing customers keep the version they bought, see [What existing customers keep](/docs/features/pricing-as-code/versioning#what-existing-customers-keep).

### When the draft and the file disagree <a id="when-the-draft-and-the-file-disagree"></a>
`draft` stops with a conflict when the draft on Polar has changes your file lacks, such as a teammate’s changes that were never committed to the config file. Pick one:

| Command | What it does |
|---|---|
| `polar config draft --force` | Makes the draft match your file and discards the other changes |
| `polar config reset` | Rewrites your file to match Polar: the draft if there is one, the live catalog otherwise. Comments in the file are lost |

### Sandbox and production <a id="sandbox-and-production"></a>
Sandbox and production are separate organizations with separate catalogs, but the file doesn’t record which one it belongs to, so the same file works for both. Check which organization is active with `polar auth whoami`, or pass `--org` to target one for a single command.

## Generate types <a id="generate-types"></a>
Supported languages: Python

> [!NOTE]
> `types` only writes Python. Skip this section if you have a TypeScript config, which is already type-checked as you write it.
Your app refers to products, benefits and meters by external ID, and a typo in one of those strings only fails at run time. With a JSON config, generate them as constants and types your app imports:
Terminal

```bash
polar config types
```
It writes one file next to the config, with every external ID, custom field slug and event name in it. For a Python project that is `polar_types.py`:

```python
from polar_types import Benefits, Events, Meters, Products, custom_field_data

Products.pro      # "pro"
Events.api_call   # "api_call", from the meters' filters

custom_field_data(vat_number="SE123", newsletter=True)
# {"vat-number": "SE123", "newsletter": True}
```
`custom_field_data` takes one argument per custom field in the config, typed by the field: a string for text and date fields, an integer for numbers, a boolean for checkboxes and one of the options for a select. Pass its result as `custom_field_data` when you create a checkout. The slugs alone are in `CustomFields`.

- Run it again after every change to the config and commit the file. Don’t edit it by hand.
- `polar config types --check` writes nothing and fails when the file is missing or out of date.

## Deprecate and prune <a id="deprecate-and-prune"></a>
You can’t remove a product from the file while customers still use it: `validate` reports it as an error. Mark it deprecated instead, then draft and publish:
polar.config.ts
polar.config.json

```text
legacy_pro: product('Pro (2025)')
  .prices(fixed().amount(usd(19)))
  .recurring('monthly')
  .deprecated(),
```

```json
{
  "external_id": "legacy_pro",
  "name": "Pro (2025)",
  "deprecated": true,
  ...
}
```
A deprecated entry is left out of the next version, so nothing new can use it while the customers who have it keep it. See [Stop selling something](/docs/features/pricing-as-code/versioning#stop-selling-something).
Once nobody uses a deprecated entry, remove it from the file:
Terminal

```bash
polar config prune
```
`prune` removes every deprecated entry nothing uses any more. It only edits your file and changes nothing on Polar.

### Change what a meter counts <a id="change-what-a-meter-counts"></a>
Polar rejects a change to the filter or aggregation of a meter with billed usage. Add a new meter under a new external ID, point your prices and benefits at it, and deprecate the old one.

## Run it in CI <a id="run-it-in-ci"></a>
CI can show every pricing change on its pull request and release it when the pull request merges.
1

Create two access tokens
CI signs in with two [organization access tokens](/docs/integrate/oat) stored as repository secrets: a read-only one for pull requests and a write one for the main branch. Only an owner or admin can create them.
Terminal
```bash
polar auth token \
  --scope organizations:read --scope meters:read --scope benefits:read \
  --scope products:read --scope catalogs:read \
  | gh secret set POLAR_READ_TOKEN

polar auth token \
  --scope organizations:write --scope meters:write --scope benefits:write \
  --scope products:write --scope catalogs:write \
  | gh secret set POLAR_WRITE_TOKEN
```
Piping into `gh secret set` keeps the token off your screen.
2

Add the workflow
This one is for GitHub Actions and a TypeScript config at the root of the repository.
.github/workflows/polar-config.yml
```text
name: Polar billing config

on:
  pull_request:
    paths: [polar.config.ts]
  push:
    branches: [main]
    paths: [polar.config.ts]

jobs:
  validate:
    if: github.event_name == 'pull_request' && github.event.pull_request.head.repo.full_name == github.repository
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22 }
      - run: npm ci
      - run: npm install -g @polar-sh/cli
      - run: polar config validate --pr-comment
        env:
          POLAR_ACCESS_TOKEN: ${{ secrets.POLAR_READ_TOKEN }}
          GITHUB_TOKEN: ${{ github.token }}

  release:
    if: github.event_name == 'push'
    runs-on: ubuntu-latest
    environment: production
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22 }
      - run: npm ci
      - run: npm install -g @polar-sh/cli
      - run: polar config draft --confirm
        env:
          POLAR_ACCESS_TOKEN: ${{ secrets.POLAR_WRITE_TOKEN }}
      - run: polar config publish --confirm
        env:
          POLAR_ACCESS_TOKEN: ${{ secrets.POLAR_WRITE_TOKEN }}
```
What it does:

- **On a pull request** that changes the config, `validate --pr-comment` posts what would change as one comment and updates it on every push. The job fails when the config has errors, so a broken config can’t merge. Pull requests from forks are skipped, because they get no secrets.
- **On a merge to main**, it saves the draft and publishes it. Remove the `publish` step if a person should publish after the merge.
To adapt it:

- **JSON config:** drop `npm ci` and point `paths` at `polar.config.json`. Add `polar config types --check` to the `validate` job if you generate types.
- **Sandbox organization:** set `POLAR_ENVIRONMENT: sandbox` on the steps that run `polar`.
- **Approval before release:** `environment: production` is a GitHub environment, so giving it a required reviewer makes every pricing change wait for a person’s approval after the merge.
- **Other CI systems:** `--pr-comment` also works in Buildkite for a repository on GitHub. Elsewhere, run the same commands without it.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Pricing as Code](/docs/features/pricing-as-code/overview) | What it is and what changes when you adopt it |
| [Versioning](/docs/features/pricing-as-code/versioning) | Drafts, versions, external IDs and what existing customers keep |
| [`polar config` reference](/docs/integrate/cli/reference/config) | Every command, argument and flag |
| [Usage](/docs/concepts/usage) | Events, meters and metered prices |
