---
title: List Orders - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/list-orders
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:09.804558Z'
content_hash: faa4e8d990f898887d69b0e764708b1cdd6f287fa1d059a0a7d84839fd773dff
breadcrumbs: []
parent: null
order: 733
license: null
---

Orders

# List Orders <a id="page-title"></a>

List orders of the authenticated customer.
GET
/
v1
/
customer-portal
/
orders
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.customer_portal.orders.iter_list(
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

for await (const item of polar.customerPortal.orders.iterList(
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
  --url https://api.polar.sh/v1/customer-portal/orders/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/orders/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/orders/",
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

	url := "https://api.polar.sh/v1/customer-portal/orders/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/orders/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/orders/")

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
      "product": {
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
        "prices": [
          {
            "created_at": "2026-01-01T00:00:00.000000Z",
            "modified_at": "2026-01-01T00:00:00.000000Z",
            "id": "<string>",
            "source": "catalog",
            "amount_type": "fixed",
            "price_currency": "<string>",
            "tax_behavior": "location",
            "is_archived": true,
            "product_id": "<string>",
            "price_amount": 123
          }
        ],
        "benefits": [
          {
            "id": "<string>",
            "created_at": "2026-01-01T00:00:00.000000Z",
            "modified_at": "2026-01-01T00:00:00.000000Z",
            "type": "custom",
            "description": "<string>",
            "selectable": true,
            "deletable": true,
            "is_deleted": true,
            "organization_id": "<string>"
          }
        ],
        "medias": [
          {
            "id": "<string>",
            "organization_id": "<string>",
            "name": "<string>",
            "path": "<string>",
            "mime_type": "<string>",
            "size": 123,
            "storage_version": "<string>",
            "checksum_etag": "<string>",
            "checksum_sha256_base64": "<string>",
            "checksum_sha256_hex": "<string>",
            "last_modified_at": "2026-01-01T00:00:00.000000Z",
            "version": "<string>",
            "service": "product_media",
            "is_uploaded": true,
            "created_at": "2026-01-01T00:00:00.000000Z",
            "size_readable": "<string>",
            "public_url": "<string>"
          }
        ],
        "organization": {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "display_name": "<string>",
          "name": "<string>",
          "slug": "<string>",
          "avatar_url": "<string>",
          "proration_behavior": "invoice",
          "allow_customer_updates": true,
          "customer_portal_settings": {
            "usage": {
              "show": true
            },
            "subscription": {
              "update_seats": true,
              "update_plan": true,
              "update_units": true,
              "pause": true
            },
            "customer": {
              "allow_email_change": true
            }
          },
          "organization_features": {
            "checkout_localization_enabled": false
          }
        }
      },
      "subscription": {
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
      "is_payment_required": true,
      "is_payment_setup_required": true,
      "payment_processor_metadata": {},
      "refundable_amount": 9000,
      "refundable_tax_amount": 720,
      "seats": 123,
      "next_payment_attempt_at": "2026-01-01T00:00:00.000000Z"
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
customer\_session
member\_session
Authorization
string
header
required

Customer session tokens are specific tokens that are used to authenticate customers on your organization. You can create those sessions programmatically using the [Create Customer Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:read
customer\_session
customer_portal:write
customer\_session
customer_portal:read
member\_session
customer_portal:write
member\_session

#### Query Parameters
product_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by product ID.
The product ID.
product_billing_type
enum\<string\>
enum\<string\>\[\]
Filter by product billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases.
Available options
:
`one_time`
,
`recurring`
subscription_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by subscription ID.
The subscription ID.
query
string | null
Search by product or organization name.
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
`amount`
,
`-amount`
,
`net_amount`
,
`-net_amount`
,
`product`
,
`-product`
,
`subscription`
,
`-subscription`
#### Response
200
application/json

Successful Response
items
CustomerOrder · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
