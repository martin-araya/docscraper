---
title: Benefits - Polar
source_url: https://polar.sh/docs/concepts/benefits
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:11.409430Z'
content_hash: f6787d5279102d40626d2b6865ae2154ca6d5e12e23e8c9a47858286a8b3bf59
breadcrumbs: []
parent: null
order: 10
license: null
---

Core concepts

# Benefits <a id="page-title"></a>

What customers get from you: benefit types, grants and revocation, and checking access.
A **benefit** is something a customer receives from you: usage credits, a feature flag, a shared Slack channel, a license key. Customers get benefits automatically when they buy a product, and you can also grant them to any customer directly, without a purchase. Other platforms call these **entitlements**.
Benefits are standalone objects. You create a benefit once and attach it to as many products as you like. Changing the benefit updates it everywhere.
## Benefit types <a id="benefit-types"></a>

| Type | What the customer gets |
|---|---|
| [Meter Credits](/docs/features/usage-based-billing/credits) | Units credited to a [meter](/docs/concepts/usage) |
| [Feature Flag](/docs/features/benefits/feature-flags) | A flag, with metadata, that your application checks |
| [Shared Slack Channel](/docs/features/benefits/slack-shared-channel) | A Slack Connect channel with your team |
| [Custom](/docs/features/benefits/custom) | Anything else, delivered by you |
| [License Keys](/docs/features/benefits/license-keys) | A unique key, with optional activation limits and expiry |
| [File Downloads](/docs/features/benefits/file-downloads) | Files to download from the Customer Portal |
| [GitHub Repository Access](/docs/features/benefits/github-access) | An invitation to a private repository |
| [Discord Invite](/docs/features/benefits/discord-access) | An invitation to a server, with roles |

## Grants <a id="grants"></a>
When a customer gets a benefit, Polar creates a **benefit grant**: the record that this customer holds this benefit, and why. A grant comes from a purchase or from you granting it directly.

- A **one-time purchase** grants its benefits for good, unless you revoke them when refunding the order.
- A **subscription** grants them while it’s `active` or `trialing`, and revokes them when it ends.
- With [seat-based pricing](/docs/features/seat-based-pricing), each team member who claims a seat gets their own grants.
- A **manual grant** gives a customer a benefit without any order: a trial of a feature, a goodwill gesture, a deal agreed outside checkout. It lasts until you revoke it. See [Grant or revoke a benefit manually](/docs/features/benefits/introduction#grant-or-revoke-a-benefit-manually).
Polar delivers integrated benefits automatically. It generates the license key, sends the GitHub invitation or adds the Discord role, and removes access again on revocation. Custom benefits are delivered by you, and your application enforces feature flags and credits.

## Checking access in your application <a id="checking-access-in-your-application"></a>
Most benefits work without any code. For the ones your application enforces, like feature flags or credits, read the customer’s granted benefits from the [customer state](/docs/integrate/customer-state).

## In the dashboard, CLI or your agent <a id="in-the-dashboard-cli-or-your-agent"></a>
Benefits live under **Catalog → Benefits** in the dashboard. The same tasks work from your terminal and your agent. See the [CLI reference](/docs/integrate/cli/reference) and the [MCP server](/docs/integrate/mcp).

| Task | Dashboard | CLI | MCP operation |
|---|---|---|---|
| Create a benefit | **Catalog → Benefits → Create Benefit** | `polar benefits create` | `benefits_create` |
| List who holds a benefit | **Benefit Grants** on the benefit’s page | `polar benefits grants <id>` | `benefits_grants` |
| List grants across customers | Per benefit only | `polar benefit_grants list` | `benefit_grants_list` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Benefits](/docs/features/benefits/introduction) | Create and manage benefits |
| [Customer state](/docs/integrate/customer-state) | Read a customer’s granted benefits in one call |
| [Benefits API](/docs/api-reference/current/benefits/list-benefits) | Manage benefits programmatically |
| [Benefit grants API](/docs/api-reference/current/benefit-grants/list-benefit-grants) | List grants across customers |
