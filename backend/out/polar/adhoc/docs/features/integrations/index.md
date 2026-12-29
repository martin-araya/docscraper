---
title: Third-party integrations - Polar
source_url: https://polar.sh/docs/features/integrations
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:19.815894Z'
content_hash: 9312efb1ef9760b99992a3c06ab629adcf53cae4f8a3325486892da07c28df44
breadcrumbs: []
parent: null
order: 124
license: null
---

Organization

# Third-party integrations <a id="page-title"></a>

Find third-party tools that connect to Polar for affiliates, support, websites, regional pricing and automation, with links to their setup guides.
These tools connect to your Polar organization. Each one is built and maintained by its vendor, so follow the vendor’s guide to set it up and contact them for support.
| Integration | What it does | How it connects | Setup guide |
|---|---|---|---|
| **Affonso** | Run an affiliate program and track affiliate-driven sales | An organization access token and a webhook endpoint | [affonso.io](https://affonso.io/polar-affiliate-program) |
| **EvenDeals** (formerly ParityDeals) | Show discounts by country or holiday, for purchasing power parity pricing. Creates and manages discounts in Polar. | OAuth | [evendeals.com](https://www.evendeals.com/integrations/polar) |
| **Fernand** | Show customer payments and product access next to each support conversation | **Connect Polar** in Fernand’s integration settings | [getfernand.com](https://getfernand.com/) |
| **Framer** | Sell products on a Framer site without building a checkout | The Polar plugin in the Framer Marketplace | [framer.com](https://www.framer.com/marketplace/plugins/polar/) |
| **Raycast** | View orders, subscriptions and customers from Raycast | The Polar extension in the Raycast Store | [raycast.com](https://www.raycast.com/emilwidlund/polar) |
| **Zapier** | Trigger workflows in other apps from Polar events | Connect your Polar account in Zapier | [zapier.com](https://zapier.com/apps/polar/integrations) |

## Before you connect one <a id="before-you-connect-one"></a>

- **Prefer OAuth** when the vendor offers it, over pasting a long-lived token.
- **Scope access tokens.** If a tool asks for an [organization access token](/docs/integrate/oat), give it only the scopes it needs, and give each tool its own token so you can revoke it on its own.
- **Try it in the sandbox first** if the vendor supports it. See [Sandbox](/docs/integrate/sandbox).

## Build your own <a id="build-your-own"></a>
To connect a tool that isn’t listed, use the Polar API with [webhooks](/docs/integrate/webhooks/endpoints), or [OAuth](/docs/integrate/oauth2/introduction) for an app other Polar users can connect. For quick lookups from your terminal or agent, `polar orders list`, `polar subscriptions list` and `polar customers list` in the [CLI](/docs/integrate/cli/introduction), or the [MCP server](/docs/integrate/mcp), cover what most dashboards show.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Access tokens](/docs/integrate/oat) | Create a token for a tool, with scopes |
| [OAuth](/docs/integrate/oauth2/introduction) | Let a third-party app act on behalf of a Polar user |
| [Webhook endpoints](/docs/integrate/webhooks/endpoints) | Send Polar events to another service |
