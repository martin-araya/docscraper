---
title: Usage - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/introduction
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:35.492819Z'
content_hash: 739051f44b3ed68ae695354ad427b55df296c13635c3e8badbeab96026077caf
breadcrumbs: []
parent: null
order: 60
license: null
---

Usage

# Usage <a id="page-title"></a>

How Polar tracks customer usage across three steps: create meters, send events from your app, and monitor usage in the dashboard or in code.
**Usage** tracks what each customer does in your product. Your application sends raw **events**, and **meters** filter and aggregate them into a usage number per customer.
Tracking usage doesn’t require charging for it. Send events and create meters on their own to see feature adoption and unit costs, then add credits or metered pricing whenever you’re ready. See [Usage: events & meters](/docs/concepts/usage) for the conceptual model.
## The workflow <a id="the-workflow"></a>
Usage splits cleanly between configuration and views (Dashboard, CLI or your agent) and application integration (your server code).
1

Create meters
Define which events count and how to add them up. Configure meters in the dashboard, with the CLI, through the MCP server, in [Pricing as Code](/docs/features/pricing-as-code/overview) or via the API.
New meters backfill from events you’ve already sent, so you can define them before or after you start tracking. See [Meters](/docs/features/usage-based-billing/meters).
2
Track usage
Send raw events from your application backend whenever a customer performs a metered action. Event ingestion is API and SDK only.
Use `polar.track()` for custom events in [Send events](/docs/features/usage-based-billing/event-ingestion), or wrap an LLM, S3 client, stream or OpenTelemetry tracer with an [ingestion strategy](/docs/features/usage-based-billing/ingestion-strategies/ingestion-strategy).
3
Monitor usage
Read aggregated usage and balances where you need them:
- [In the dashboard](/docs/features/usage-based-billing/monitor-dashboard) for charts, customer breakdowns, raw event logs and quick CLI or agent lookups.
- [In your application](/docs/features/usage-based-billing/monitor-application) to check credit balances, gate features, render usage charts or surface usage to customers.

## Build on top of usage <a id="build-on-top-of-usage"></a>
Once events and meters are running, layer billing and unit economics on the same data:

## Credits <a id="_R_3t5dfehld74t9_"></a>
Include prepaid usage in a product or grant manual credits to a customer’s meter balance.

## Cost insights <a id="_R_5t5dfehld74t9_"></a>
Attach `_cost` and `_llm` metadata to events to compare what customers cost you with revenue.

## Usage-based pricing <a id="_R_7t5dfehld74t9_"></a>
Attach per-unit, volume or graduated metered prices to recurring products in your catalog.
