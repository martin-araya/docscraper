---
title: List Orders - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/orders/list-orders
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:20.222369Z'
content_hash: 70822fd28a89d0be5afe2cf76be86b582d80f0a8a5b2dfa6ef2d5769448a39cb
breadcrumbs: []
parent: null
order: 626
license: null
---

Orders

# List Orders <a id="page-title"></a>

List orders.
**Scopes**: `orders:read`
GET
/
v1
/
orders
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.orders.iter_list(
    page=1,
    limit=10,
    sorting=['-created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.orders.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "-created_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/orders/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/orders/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/orders/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>"
  ],
]);

$response = curl_exec($curl);
$err = curl_error($curl);

curl_close($curl);

if ($err) {
  echo "cURL Error #:" . $err;
} else {
  echo $response;
}
```

```go
package main

import (
	"fmt"
	"net/http"
	"io"
)

func main() {

	url := "https://api.polar.sh/v1/orders/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/orders/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/orders/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
422

```json
{
  "items": [
    {
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "status": "paid",
      "paid": true,
      "subtotal_amount": 10000,
      "discount_amount": 1000,
      "net_amount": 9000,
      "tax_amount": 720,
      "tax_behavior": "inclusive",
      "total_amount": 9720,
      "applied_balance_amount": 0,
      "due_amount": 0,
      "refunded_amount": 0,
      "refunded_tax_amount": 0,
      "currency": "usd",
      "billing_reason": "purchase",
      "billing_name": "<string>",
      "billing_address": {
        "country": "US",
        "line1": "<string>",
        "line2": "<string>",
        "postal_code": "<string>",
        "city": "<string>",
        "state": "<string>"
      },
      "tax_id": {
        "[0]": "<string>"
      },
      "invoice_number": "<string>",
      "is_invoice_generated": true,
      "receipt_number": "<string>",
      "units": 123,
      "customer_id": "<string>",
      "product_id": "<string>",
      "discount_id": "<string>",
      "subscription_id": "<string>",
      "checkout_id": "<string>",
      "metadata": {},
      "platform_fee_amount": 500,
      "platform_fee_currency": "usd",
      "customer": {
        "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "metadata": {},
        "email_verified": true,
        "type": "individual",
        "name": "John Doe",
        "billing_name": "John Doe",
        "billing_address": {
          "country": "US",
          "line1": "<string>",
          "line2": "<string>",
          "postal_code": "<string>",
          "city": "<string>",
          "state": "<string>"
        },
        "tax_id": {
          "[0]": "<string>"
        },
        "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
        "deleted_at": "2026-01-01T00:00:00.000000Z",
        "first_user_event_at": "2026-01-01T00:00:00.000000Z",
        "avatar_url": "https://www.gravatar.com/avatar/xxx?d=404",
        "external_id": "usr_1337",
        "email": "customer@example.com",
        "locale": "<string>",
        "default_payment_method_id": "<string>"
      },
      "product": {
        "metadata": {},
        "id": "<string>",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "trial_interval": "day",
        "trial_interval_count": 123,
        "name": "<string>",
        "description": "<string>",
        "visibility": "draft",
        "recurring_interval": "day",
        "recurring_interval_count": 123,
        "meter_interval": "day",
        "meter_interval_count": 123,
        "is_recurring": true,
        "is_archived": true,
        "organization_id": "<string>",
        "catalog_id": "<string>",
        "is_current": true
      },
      "discount": {
        "duration": "once",
        "type": "fixed",
        "amounts": {
          "eur": 900,
          "usd": 1000
        },
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "metadata": {},
        "name": "<string>",
        "code": "<string>",
        "starts_at": "2026-01-01T00:00:00.000000Z",
        "ends_at": "2026-01-01T00:00:00.000000Z",
        "max_redemptions": 123,
        "max_redemptions_per_customer": 123,
        "redemptions_count": 123,
        "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737"
      },
      "subscription": {
        "metadata": {},
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "amount": 10000,
        "currency": "usd",
        "recurring_interval": "month",
        "recurring_interval_count": 123,
        "status": "active",
        "current_period_start": "2026-01-01T00:00:00.000000Z",
        "current_period_end": "2026-01-01T00:00:00.000000Z",
        "current_meter_period_start": "2026-01-01T00:00:00.000000Z",
        "current_meter_period_end": "2026-01-01T00:00:00.000000Z",
        "trial_start": "2026-01-01T00:00:00.000000Z",
        "trial_end": "2026-01-01T00:00:00.000000Z",
        "cancel_at_period_end": true,
        "canceled_at": "2026-01-01T00:00:00.000000Z",
        "started_at": "2026-01-01T00:00:00.000000Z",
        "ends_at": "2026-01-01T00:00:00.000000Z",
        "ended_at": "2026-01-01T00:00:00.000000Z",
        "pause_at_period_end": true,
        "paused_at": "2026-01-01T00:00:00.000000Z",
        "resumes_at": "2026-01-01T00:00:00.000000Z",
        "customer_id": "<string>",
        "product_id": "<string>",
        "discount_id": "<string>",
        "checkout_id": "<string>",
        "units": 123,
        "customer_cancellation_reason": "customer_service",
        "customer_cancellation_comment": "<string>",
        "past_due_at": "2026-01-01T00:00:00.000000Z",
        "seats": 123
      },
      "items": [
        {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "label": "Pro Plan",
          "amount": 10000,
          "tax_amount": 720,
          "proration": false,
          "product_price_id": "<string>",
          "start_timestamp": "2026-01-01T00:00:00.000000Z",
          "end_timestamp": "2026-01-01T00:00:00.000000Z"
        }
      ],
      "description": "Pro Plan",
      "refundable_amount": 9000,
      "refundable_tax_amount": 720,
      "seats": 123,
      "next_payment_attempt_at": "2026-01-01T00:00:00.000000Z",
      "custom_field_data": {}
    }
  ],
  "pagination": {
    "total_count": 123,
    "max_page": 123
  }
}
```

```json
{
  "detail": [
    {
      "loc": [
        "<string>"
      ],
      "msg": "<string>",
      "type": "<string>",
      "input": "<unknown>",
      "ctx": {}
    }
  ]
}
```

#### Authorizations
pat
oat
Authorization
string
header
required

You can generate a Personal Access Token from your [settings](https://polar.sh/settings).
#### Scopes
orders:read
pat
orders:read
oat

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
product_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by product ID.
The product ID.
external_product_id
string
string\[\]
Filter by product external ID.
product_billing_type
enum\<string\>
enum\<string\>\[\]
Filter by product billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases.
Available options
:
`one_time`
,
`recurring`
discount_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by discount ID.
customer_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by customer ID.
The customer ID.
external_customer_id
string
string\[\]
Filter by customer external ID.
The customer external ID.
checkout_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by checkout ID.
subscription_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by subscription ID.
The subscription ID.
status
enum\<string\>
enum\<string\>\[\]
Filter by order status.
Available options
:
`draft`
,
`pending`
,
`paid`
,
`refunded`
,
`partially_refunded`
,
`void`
query
string | null
Filter by customer name, email or external ID, invoice number, or an order, customer, subscription or checkout ID.
created_after
string\<date-time\> | null
Only include orders created after this date
created_before
string\<date-time\> | null
Only include orders created before this date
page
integer
default:
1
Page number, defaults to 1.
limit
integer
default:
10
Size of a page, defaults to 10. Maximum is 100.
sorting
enum\<string\>\[\] | null
Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order.
Available options
:
`created_at`
,
`-created_at`
,
`status`
,
`-status`
,
`invoice_number`
,
`-invoice_number`
,
`amount`
,
`-amount`
,
`net_amount`
,
`-net_amount`
,
`customer`
,
`-customer`
,
`product`
,
`-product`
,
`discount`
,
`-discount`
,
`subscription`
,
`-subscription`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
items
Order · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
