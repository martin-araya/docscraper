---
title: API Overview - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/introduction
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:34.790602Z'
content_hash: 2f50a7e94dd2120d0f6215f8304dbf1dcf96c6df38a05acf4c587a1d55b16d13
breadcrumbs: []
parent: null
order: 588
license: null
---

Get Started

# API Overview <a id="page-title"></a>

Official SDK quickstarts, base URLs, authentication, pagination, rate limits, and API concepts
## Production Base URL <a id="_R_g55dfehld74t9_"></a>
`https://api.polar.sh/v1`

## Sandbox Base URL <a id="_R_1055dfehld74t9_"></a>
`https://sandbox-api.polar.sh/v1`

## Auth (Organization) <a id="_R_1g55dfehld74t9_"></a>
Use an **Organization Access Token (OAT)** in the `Authorization: Bearer`
header

## Official SDKs <a id="official-sdks"></a>
Use our new, fully typed SDKs to integrate with the Polar API from TypeScript or Python.
Create an [organization access token](/docs/integrate/oat), then install the SDK and make your first request:

<!-- tab: TypeScript -->

```bash
npm install @polar-sh/sdk
```
<!-- tab: TypeScript -->

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
});

const customerState = await polar.customers.getStateExternal("customer_external_id");
console.log(customerState);
```
<!-- tab: Python -->

```bash
uv add polar-sdk
```
<!-- tab: Python -->

```bash
pip install polar-sdk
```
<!-- tab: Python -->

```python
import os

from polar.v2027_01 import Polar

polar = Polar(os.environ["POLAR_ACCESS_TOKEN"])

customer_state = polar.customers.get_state_external("customer_external_id")
print(customer_state)
```
<!-- tab: uv -->

```bash
uv add polar-sdk
```
<!-- tab: pip -->

```bash
pip install polar-sdk
```
Both clients use production by default. Pass `environment="sandbox"` in Python or `environment: "sandbox"` in TypeScript to use the [sandbox environment](/docs/integrate/sandbox).

## Base URLs <a id="base-urls"></a>

| Environment | Base URL | Purpose |
|---|---|---|
| Production | `https://api.polar.sh/v1` | Real customers & live payments |
| Sandbox | `https://sandbox-api.polar.sh/v1` | Safe testing & integration work |

> [!NOTE]
> The sandbox environment is fully isolated—data, users, tokens, and
organizations created there do not affect production. Create separate tokens
in each environment.
Read more: [Sandbox Environment](/docs/integrate/sandbox)

## Authentication <a id="authentication"></a>

### Organization Access Tokens (OAT) <a id="organization-access-tokens-oat"></a>
Use an **OAT** to act on behalf of your organization (manage products, prices, checkouts, orders, subscriptions, benefits, etc.).

```text
Authorization: Bearer polar_oat_xxxxxxxxxxxxxxxxx
```

> [!NOTE]
> Create OATs in your organization settings. See: [Organization Access
Tokens](/docs/integrate/oat)

> [!NOTE]
> Never expose an OAT in client-side code, public repos, or logs. If leaked, it
will be revoked automatically by our secret scanning integrations.

### Customer Access Tokens <a id="customer-access-tokens"></a>
Do **not** use OATs in the browser. For customer-facing flows,  server-side, then use the returned **customer access token** with the **Customer Portal API** to let a signed-in customer view their own orders, subscriptions, and benefits.

## Core API vs Customer Portal API <a id="core-api-vs-customer-portal-api"></a>

| Aspect | Core API | Customer Portal API |
|---|---|---|
| Audience | Your server / backend | One of your customer |
| Auth Type | Organization Access Token (OAT) | Customer Access Token |
| Scope | Full org resources (products, orders, subscriptions, benefits, checkout) | Only the authenticated customer’s data |
| Typical Use | Admin dashboards, internal tools, automation, provisioning | Building a custom customer portal or gated app |
| Token Creation | Via dashboard (manual) | Via `/v1/customer-sessions/` (server-side) |
| Sensitive Operations | Yes (create/update products, issue refunds, etc.) | No (read/update only what the customer owns) |

> [!NOTE]
> The Customer Portal API is a *restricted* surface designed for safe exposure
in user-facing contexts (after exchanging a session). It cannot perform
privileged org-level mutations like creating products or issuing refunds.

## Quick Examples <a id="quick-examples"></a>
curl (Production - Core API)
curl (Sandbox - Core API)
curl (Customer Portal API)

```bash
curl https://api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_OAT" \
  -H "Accept: application/json"
```

```bash
curl https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_OAT_SANDBOX" \
  -H "Accept: application/json"
```

```bash
curl https://api.polar.sh/v1/customer-portal/orders/ \
  -H "Authorization: Bearer $POLAR_CUSTOMER_TOKEN" \
  -H "Accept: application/json"
```

## Pagination <a id="pagination"></a>
List endpoints in the Polar API support pagination to help you efficiently retrieve large datasets. Use the `page` and `limit` query parameters to control pagination.

### Query Parameters <a id="query-parameters"></a>

| Parameter | Type | Default | Max | Description |
|---|---|---|---|---|
| `page` | integer | `1` | - | Page number, starting from 1 |
| `limit` | integer | `10` | `100` | Number of items to return per page (window size) |

> [!NOTE]
> The `page` parameter works as a window offset. For example, `page=2&limit=10`
means the API will skip the first 10 elements and return the next 10.

### Response Format <a id="response-format"></a>
All paginated responses include a `pagination` object with metadata about the current page and total results:

| Field | Type | Description |
|---|---|---|
| `total_count` | integer | Total number of items matching your query across all pages |
| `max_page` | integer | Total number of pages available, given the current `limit` value |

### Example <a id="example"></a>
Let’s say you want to fetch products with a limit of 100 items per page:
Request
Response

```bash
curl https://api.polar.sh/v1/products/?page=1&limit=100 \
  -H "Authorization: Bearer $POLAR_OAT" \
  -H "Accept: application/json"
```

```json
{
  "items": [
    {
      "id": "...",
      "name": "Product 1",
      ...
    },
    ...
  ],
  "pagination": {
    "total_count": 250,
    "max_page": 3
  }
}
```
In this example:

- `total_count=250` indicates there are 250 total products
- `limit=100` means each page contains up to 100 products
- `max_page=3` means you need to make 3 requests to retrieve all products (pages 1, 2, and 3)

> [!NOTE]
> To retrieve all pages, increment the `page` parameter from `1` to `max_page`.
Our SDKs provide built-in pagination helpers to automatically iterate through
all pages.

## Rate Limits <a id="rate-limits"></a>
Polar API has rate limits to ensure fair usage and maintain performance. Limits differ between the **Sandbox** and **Production** environments.

### Production <a id="production"></a>

- **500 requests per minute** per organization/customer or OAuth2 Client.

### Sandbox <a id="sandbox"></a>

- **100 requests per minute** per organization/customer or OAuth2 Client.
Unauthenticated , , and  endpoints are limited to **3 requests per second** in both environments.
If you exceed the rate limit, you will receive a `429 Too Many Requests` response. The response will include a `Retry-After` header indicating how long you should wait before making another request.

> [!NOTE]
> Organizations requiring higher rate limits for production workloads may
contact our support team to discuss elevated limits.
