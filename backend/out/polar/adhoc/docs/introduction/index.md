---
title: Introduction - Polar
source_url: https://polar.sh/docs/introduction
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:57.785862Z'
content_hash: bdfea0ebbef010de66e804d8c97c3b13e1258f160c2cce8bc24e54e2476dcecf
breadcrumbs: []
parent: null
order: 0
license: null
---

Get started

# Introduction <a id="page-title"></a>

Start here to see what Polar, an open source billing platform and Merchant of Record (MoR), covers and where to begin your integration.
Polar covers the loop every software business runs to grow revenue, from granting access to improving prices.
## Usage <a id="_R_4l5dfehld74t9_"></a>
Grant access with [benefits](/docs/concepts/benefits) like [credits](/docs/features/usage-based-billing/credits), [feature flags](/docs/features/benefits/feature-flags) and [Slack Connect](/docs/features/benefits/slack-shared-channel), and track usage in real time.

## Billing <a id="_R_8l5dfehld74t9_"></a>
[Subscriptions](/docs/features/subscriptions/introduction) and [checkout](/docs/features/checkout/session) for any pricing model, with automatic credit renewals and [dunning](/docs/features/subscriptions/failed-payments).

## Customers <a id="_R_cl5dfehld74t9_"></a>
Manage customers, benefits and billing from the dashboard, [CLI](/docs/integrate/cli/introduction), or [MCP](/docs/integrate/mcp) and [AI plugins](/docs/agents/skills-and-plugins).

## Pricing <a id="_R_gl5dfehld74t9_"></a>
Iterate on pricing using [Customer Cost Insights](/docs/features/cost-insights/introduction), while existing subscribers keep the price they signed up at.

## Scale your product, not operations <a id="_R_t5dfehld74t9_"></a>
As the Merchant of Record, we calculate, collect and remit sales tax and VAT worldwide and work to prevent fraud and chargebacks.

## Integrate usage-based credits in 5 minutes <a id="integrate-usage-based-credits-in-5-minutes"></a>
Terminal

```bash
# Install Polar CLI
curl -fsSL https://polar.sh/install.sh | bash

# Set up the Polar plugin, MCP server and skills for your coding agent
polar agent setup

# Signup, onboard and implement Polar for Billing
claude "Set up Polar in this project with the setup-polar skill. Then follow https://polar.sh/docs/quickstart/overview to add usage-based billing with credits: track usage, create products, add a checkout flow, handle webhooks, and gate paid features by subscription and credit balance."
```
Your agent signs itself up through [`auth.md`](/docs/agents/signup), starting in the sandbox so you can test with test cards, and hands the organization to you with a claim code. When you’re ready to take real payments, it does the same in production. See [Build with agents](/docs/agents/overview) for the other ways to connect it.
Prefer to set things up yourself? [Sign up](https://sandbox.polar.sh/start) for a sandbox organization, create your products and meters in the dashboard, and follow the [quickstart](/docs/quickstart/overview).

## Quickstart <a id="_R_655dfehld74t9_"></a>
Track usage, sell a plan with included credits, add checkout and sync access. In TypeScript, Python or cURL.

## How Polar works <a id="_R_a55dfehld74t9_"></a>
The building blocks behind Polar and how they fit together.

## Designed for developers & agents <a id="designed-for-developers-&-agents"></a>
Anything you can click in the dashboard, you can run from your terminal or prompt from your agent.

## MCP server <a id="_R_6t5dfehld74t9_"></a>
Claude, ChatGPT, Cursor, Codex and more.

## CLI <a id="_R_at5dfehld74t9_"></a>
Every resource, plus local webhooks.

## Sandbox <a id="_R_et5dfehld74t9_"></a>
Test everything. No real money.

## SDKs <a id="_R_it5dfehld74t9_"></a>
Typed clients for TypeScript and Python.

## Framework adapters <a id="_R_mt5dfehld74t9_"></a>
Next.js, Nuxt, Laravel, Better Auth and more.

## Open source <a id="_R_qt5dfehld74t9_"></a>
Apache 2.0. Built in the open.
