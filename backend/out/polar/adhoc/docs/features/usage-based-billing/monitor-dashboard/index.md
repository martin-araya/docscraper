---
title: Monitor usage in the dashboard - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/monitor-dashboard
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:01.047447Z'
content_hash: e9419fab12d8d7fcc27b0bccefbca9295579b916db0cec75a4e0ddc7a8da7e69
breadcrumbs: []
parent: null
order: 67
license: null
---

Monitor usage

# Monitor usage in the dashboard <a id="page-title"></a>

Inspect meter charts, per-customer balances, raw events and event labels from the Polar dashboard, CLI or your agent.
Inspect usage across your organization or for one customer from the Polar dashboard, the CLI or your agent. To read usage, check balances or enforce limits from your application code, see [Monitor usage in your application](/docs/features/usage-based-billing/monitor-application).
## Meters <a id="meters"></a>
Open **Catalog → Meters** and select a meter to inspect its usage across two tabs:

- **Overview**: a usage chart (`24h`, `7d`, `30d`, `90d` or `12m`), a preview of top customers, recent matched events with expandable metadata, and the meter’s filter and aggregation settings.
- **Customers**: every customer with usage on the meter. Select a customer to open their meter detail view, where you can check their current billing period, view credit history, click **Add credits** or jump to **Customer’s events** in the events explorer.

## Per-customer usage <a id="per-customer-usage"></a>
To check every meter for one customer:

- Open **Customers** and select the customer
- Open the **Usage** tab to see a table of every meter they use, with **Meter**, **Plan**, **Consumed**, **Credited**, **Balance** and **Overage**
- Select any meter row to view its usage chart for that customer, or click **Add credits** to grant manual credits
- Open the **Events** tab to inspect the raw events for that customer

## Raw events <a id="raw-events"></a>
Open **Analytics → Events** to browse every event recorded in your organization, alongside a volume histogram. Use the sidebar filters to narrow the log:

- **Timeline**: pick a preset or custom date range
- **Events**: filter by one or more event names
- **Customers**: scope to specific customers
- **Source**: filter by **User** (events your application sent) or **System** (events Polar wrote, such as `meter.credited`)
- **Cost**: show **Only with cost** events carrying `_cost` metadata
- **LLM**: show **Only LLM events** carrying `_llm` metadata
- **Metadata**: filter by exact metadata key-value pairs
- **Sorting**: sort by **Newest** or **Oldest**
Select any event row to inspect its metadata, timestamp, event ID and linked customer.

### Label event types <a id="label-event-types"></a>
Event names appear as raw slugs like `ai_usage` by default. Set a readable label on an event type so it displays cleanly across the dashboard:

<!-- tab: CLI -->

```bash
polar event_types list --query ai_usage
polar event_types update <event-type-id> --label "AI usage"
```
<!-- tab: Prompt -->

```text
Rename the ai_usage event type to "AI usage" in my Polar sandbox organization.
```

## Query from the CLI or your agent <a id="query-from-the-cli-or-your-agent"></a>
You can check meter totals, customer balances and event names from your terminal or through the [Polar MCP server](/docs/integrate/mcp):

<!-- tab: CLI -->

```text
# Read a meter's usage over a time range for one customer
polar meters quantities <meter-id> --external-customer-id user_123 \
  --start-timestamp 2026-11-01T00:00:00Z --end-timestamp 2026-12-01T00:00:00Z --interval day

# List a customer's balances across all meters
polar customer_meters list --external-customer-id user_123

# List the event names Polar has received
polar events list_names
```
<!-- tab: Prompt -->

```text
Show customer user_123's current meter balances and their daily AI tokens usage for November 2026 in my Polar sandbox organization.
```

| Task | CLI | MCP operation |
|---|---|---|
| Read meter usage over time | `polar meters quantities <id>` | `meters_quantities` |
| Read customer balances | `polar customer_meters list` | `customer_meters_list` |
| List event names | `polar events list_names` | `events_list_names` |
| Inspect one event | `polar events get <id>` | `events_get` |
| Label an event type | `polar event_types update <id>` | `event_types_update` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Monitor usage in your application](/docs/features/usage-based-billing/monitor-application) | Read balances, gate access and build in-app usage charts |
| [Meters](/docs/features/usage-based-billing/meters) | Create and configure filters, aggregations and units |
| [Send events](/docs/features/usage-based-billing/event-ingestion) | Ingest usage events from your server |
| [Credits](/docs/features/usage-based-billing/credits) | Grant prepaid units and reverse manual credits |
| [Cost insights](/docs/features/cost-insights/introduction) | Track costs, traces and gross margin per customer |
