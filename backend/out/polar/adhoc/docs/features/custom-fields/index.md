---
title: Custom fields - Polar
source_url: https://polar.sh/docs/features/custom-fields
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:22.324588Z'
content_hash: aafc6c96dbda559d014356a1de21ba2484dfbd3b2365a56e4c9503a00bbfc1dd
breadcrumbs: []
parent: null
order: 90
license: null
---

Checkout

# Custom fields <a id="page-title"></a>

Collect extra information at checkout, like a terms checkbox or a company size, and read the answers from orders, subscriptions and webhooks.
**Custom fields** add your own inputs to the checkout form: a terms checkbox, a newsletter opt-in, a “How did you hear about us?” select. You define fields once for your organization, then attach them to products.
The answers are stored under `custom_field_data` on the checkout, order and subscription, keyed by each field’s slug.
## Field types <a id="field-types"></a>

| Dashboard | API `type` | Input | Stored as | Constraints (`properties`) |
|---|---|---|---|---|
| **Text** | `text` | Text input, or a textarea | String | `textarea`, `min_length`, `max_length` |
| **Number** | `number` | Number input | Whole number (32-bit integer) | `ge` (minimum), `le` (maximum) |
| **Date** | `date` | Date picker | ISO 8601 date | `ge`, `le`, as Unix timestamps in the API |
| **Checkbox** | `checkbox` | Checkbox | `true` or `false` | A required checkbox must be checked |
| **Select** | `select` | Dropdown | The option’s `value` | `options`: a list of `{ "value", "label" }`, at least one |
Every type also takes a **Label**, **Help text** and **Placeholder** (`form_label`, `form_help_text` and `form_placeholder` in `properties`). The label and help text support basic Markdown, including links. Without a `form_label`, the field’s name is the label.
The type can’t be changed after creation.

## Create a field <a id="create-a-field"></a>

<!-- tab: CLI -->

```bash
polar custom_fields create --type select --slug source --name "Source" \
  --properties '{"form_label":"How did you hear about us?","options":[{"value":"social_media","label":"Social media"},{"value":"friend","label":"A friend"}]}'
```
<!-- tab: Prompt -->

```text
Create a select custom field "source" in my Polar sandbox asking "How did you hear about us?", with the options Social media and A friend.
```
The **slug** is the key the answer is stored under. It’s unique within your organization and takes lowercase letters, numbers, hyphens and underscores. You can rename it later: Polar updates the answers already stored on checkouts, orders and subscriptions.
The **name** identifies the field in your dashboard.

## Add the field to a product <a id="add-the-field-to-a-product"></a>
A field only appears on the checkout of products it’s attached to. Mark it required to block the checkout until it’s filled in. A required checkbox must be checked, which suits terms acceptance.

<!-- tab: CLI -->

```bash
polar products update <product_id> \
  --attached-custom-fields '[{"custom_field_id":"<custom_field_id>","required":true}]'
```
<!-- tab: Prompt -->

```text
Attach the "source" custom field to my Pro product in my Polar sandbox and make it required.
```

## Prefill answers <a id="prefill-answers"></a>

- On a [Checkout Session](/docs/features/checkout/session), pass `custom_field_data` keyed by slug: `{ "source": "friend" }`.
- On a [Checkout Link](/docs/features/checkout/links#query-parameters), add `custom_field_data.{slug}` to the URL: `?custom_field_data.source=friend`.

## Read the answers <a id="read-the-answers"></a>
In the dashboard, open an order or subscription under **Sales**. The answers are in its **Custom Fields** section.
From the API, read `custom_field_data` on the [order](/docs/api-reference/current/orders/get-order), [subscription](/docs/api-reference/current/subscriptions/get-subscription) or checkout. The `order.created` and `subscription.created` webhooks include it too.
TypeScript
Python
cURL

```javascript
const order = await polar.orders.get(orderId);

console.log(order.custom_field_data);
// { "terms": true, "source": "social_media" }
```

```python
order = polar.orders.get(order_id)

print(order.custom_field_data)
# {"terms": True, "source": "social_media"}
```

```bash
curl https://sandbox-api.polar.sh/v1/orders/$ORDER_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" | jq .custom_field_data
```
From the CLI: `polar orders get <order_id> --fields custom_field_data`. The examples use the sandbox and API version `2026-10`.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a field | `polar custom_fields create` | `custom_fields_create` |
| List fields | `polar custom_fields list` | `custom_fields_list` |
| Get a field | `polar custom_fields get <id>` | `custom_fields_get` |
| Update a field | `polar custom_fields update <id> --type <type>` | `custom_fields_update` |
| Delete a field | `polar custom_fields delete <id>` | `custom_fields_delete` |
| Attach to a product | `polar products update <id> --attached-custom-fields '[...]'` | `products_update` |
`polar custom_fields update` requires `--type`, set to the field’s current type.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout](/docs/concepts/checkout) | How checkout works |
| [Products](/docs/features/products) | Configure the products that show your fields |
| [Checkout Sessions](/docs/features/checkout/session) | Prefill fields per session |
| [Custom Fields API](/docs/api-reference/current/custom-fields/create-custom-field) | API reference |
