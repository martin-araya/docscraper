---
title: Meters - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/meters
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:00.417092Z'
content_hash: 6c33194ddfc79005b9e60a638030c7a97806b578a5c315aa55a088f7b29f9bb8
breadcrumbs: []
parent: null
order: 61
license: null
---

Usage

# Meters <a id="page-title"></a>

Create a meter that filters and aggregates events into usage, and look up its filter operators, aggregation functions, units and edit rules.
A **meter** turns events into a usage number per customer. Its **filter** selects events, and its **aggregation** adds them up: count them, or sum, average, or take the minimum or maximum of a property. A meter works on its own as a usage report. Metered prices and credits attach to a meter when you want to charge for that usage. See [Usage](/docs/concepts/usage) for the full picture.
The examples on this page use the sandbox and API version `2026-10`.
## Create a meter <a id="create-a-meter"></a>
This meter sums `total_tokens` across `ai_usage` events, the events sent in [Send events](/docs/features/usage-based-billing/event-ingestion).

<!-- tab: CLI -->

```bash
polar meters create --name "AI tokens" --unit token \
  --filter '{"conjunction":"and","clauses":[{"property":"name","operator":"eq","value":"ai_usage"}]}' \
  --aggregation '{"func":"sum","property":"total_tokens"}'
```
<!-- tab: Prompt -->

```text
Create a meter called "AI tokens" in my Polar sandbox organization that sums total_tokens across ai_usage events, with the token unit.
```
From your code:
TypeScript
Python
cURL

```javascript
const meter = await polar.meters.create({
  name: "AI tokens",
  unit: "token",
  filter: {
    conjunction: "and",
    clauses: [{ property: "name", operator: "eq", value: "ai_usage" }],
  },
  aggregation: { func: "sum", property: "total_tokens" },
});
```

```python
meter = polar.meters.create(
    name="AI tokens",
    unit="token",
    filter={
        "conjunction": "and",
        "clauses": [{"property": "name", "operator": "eq", "value": "ai_usage"}],
    },
    aggregation={"func": "sum", "property": "total_tokens"},
)
```

```bash
export METER_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/meters/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "AI tokens",
    "unit": "token",
    "filter": {
      "conjunction": "and",
      "clauses": [{ "property": "name", "operator": "eq", "value": "ai_usage" }]
    },
    "aggregation": { "func": "sum", "property": "total_tokens" }
  }' | jq -r .id)
```
The name needs at least 3 characters. It’s shown to customers on invoices and in the Customer Portal.
A new meter counts events you’ve already sent, so you can add a meter later without changing your code.
Keep in mind that usage timestamped before a subscription started or during a free trial will not count toward the usage even if it is ingested later.

## Filters <a id="filters"></a>
A filter is a `conjunction` (`and` or `or`) and a list of `clauses`. Each clause compares one property of the event with a value. A clause can itself be a filter, so you can nest groups. In the dashboard, the top level holds condition groups: **Add condition group** adds one and **Add condition** adds a clause to it.

```json
{
  "conjunction": "or",
  "clauses": [
    { "property": "name", "operator": "eq", "value": "ai_usage" },
    {
      "conjunction": "and",
      "clauses": [
        { "property": "name", "operator": "eq", "value": "agent_run" },
        { "property": "model", "operator": "like", "value": "gpt" }
      ]
    }
  ]
}
```

### Properties <a id="properties"></a>

| Property | Matches |
|---|---|
| `name` | The event name |
| `source` | `user` for your events, `system` for events Polar writes |
| `timestamp` | The event time, compared as a Unix timestamp in seconds |
| Any other key | The metadata key with that name. `model` reads `metadata.model`. |
Use dot notation to reach into `_llm` and `_cost`, for example `_llm.total_tokens` or `_cost.amount`. A path has at most 5 levels and 255 characters. A leading `metadata.` is optional.

### Operators <a id="operators"></a>

| Dashboard | API | Works on |
|---|---|---|
| equals | `eq` | Strings, numbers, booleans |
| does not equal | `ne` | Strings, numbers, booleans |
| is greater than | `gt` | Numbers, strings |
| is greater than or equal to | `gte` | Numbers, strings |
| is less than | `lt` | Numbers, strings |
| is less than or equal to | `lte` | Numbers, strings |
| contains | `like` | Strings |
| does not contain | `not_like` | Strings |
A value is a string (up to 1,000 characters), an integer or a boolean. Types must match: the string `"77"` doesn’t equal the number `77`. The dashboard reads what you type as a number first, then as `true` or `false`, and otherwise as a string.

## Aggregation <a id="aggregation"></a>

| Function | API | Result |
|---|---|---|
| **Count** | `count` | The number of matching events. Takes no property. |
| **Sum** | `sum` | The sum of a property |
| **Average** | `avg` | The average of a property |
| **Minimum** | `min` | The smallest value of a property |
| **Maximum** | `max` | The largest value of a property |
| **Unique** | `unique` | The number of distinct values of a property. Deprecated. |

> [!NOTE]
> **Unique** is deprecated, and some organizations can’t create it. Use one of the other functions for new meters.
Like filters, the aggregation property is a metadata key or a dot path such as `_llm.total_tokens`.

> **Example**
Four events:

```json
[
  { "name": "ai_usage", "external_customer_id": "user_123", "metadata": { "total_tokens": 10 } },
  { "name": "ai_usage", "external_customer_id": "user_123", "metadata": { "total_tokens": 20 } },
  { "name": "ai_usage", "external_customer_id": "user_123", "metadata": { "total_tokens": 30 } },
  { "name": "ai_usage", "external_customer_id": "user_123", "metadata": { "total_tokens": 30 } }
]
```
Each function over `total_tokens`:

- **Count**: 4
- **Sum**: 90
- **Average**: 22.5
- **Minimum**: 10
- **Maximum**: 30
- **Unique**: 3

## Unit <a id="unit"></a>
The unit controls how prices on this meter are **displayed** to customers: on invoices, in the Customer Portal and at checkout. It doesn’t change how usage is counted or billed.

| Unit | API | Display | Use for |
|---|---|---|---|
| **Scalar** | `scalar` | $0.05 / unit | Generic counts: API calls, requests, events. The default. |
| **Token** | `token` | $20.00 / 1M tokens | LLM tokens |
| **Custom** | `custom` | Your own label | Anything else |
With **Custom**, two more fields appear:

- **Unit label** (`custom_label`): the name shown after the price, up to 32 characters. `gigabyte` shows as `$0.023 / gigabyte`. Required.
- **Unit Multiplier** (`custom_multiplier`): shows the price per that many units. `1000` shows the price per 1,000 units. Defaults to 1.
The multiplier only changes the display. The price you set is still per single unit.

## Edit a meter <a id="edit-a-meter"></a>
Open the meter and click **Edit Meter**, or call `polar meters update <id>`. You can always change the name and unit.
**The filter and aggregation lock** once the meter has billed events. Changing them then would change usage customers were already charged for. The API rejects the change with “This field can’t be updated because the meter is already aggregating events.” Create a new meter instead.

## Archive a meter <a id="archive-a-meter"></a>
Archive a meter you no longer use with **Archive Meter** on its page, or `polar meters update <id> --is-archived`. Polar blocks archiving while the meter is still used by:

- A metered price on an active product.
- An active subscription that bills it.
- A **Meter Credits** benefit.
Archived meters stop counting toward billing. **Unarchive Meter** restores it.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a meter | `polar meters create` | `meters_create` |
| List or get meters | `polar meters list`, `polar meters get <id>` | `meters_list`, `meters_get` |
| Rename, edit or archive | `polar meters update <id>` | `meters_update` |
To read usage quantities or customer balances, see [Monitor usage in the dashboard](/docs/features/usage-based-billing/monitor-dashboard) or [Monitor usage in your application](/docs/features/usage-based-billing/monitor-application).

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Usage overview](/docs/features/usage-based-billing/introduction) | The three-step usage workflow |
| [Send events](/docs/features/usage-based-billing/event-ingestion) | Ingest the events meters aggregate |
| [Monitor usage in the dashboard](/docs/features/usage-based-billing/monitor-dashboard) | Inspect meter charts, customers and raw events |
| [Monitor usage in your application](/docs/features/usage-based-billing/monitor-application) | Read balances and meter quantities in code |
| [Usage-based pricing](/docs/features/usage-based-billing/billing) | Charge for a meter’s usage |
| [Credits](/docs/features/usage-based-billing/credits) | Prepay usage on a meter |
| [Create Meter API](/docs/api-reference/current/meters/create-meter) | API reference |
