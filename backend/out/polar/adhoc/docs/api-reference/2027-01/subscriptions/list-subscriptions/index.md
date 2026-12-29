---
title: List Subscriptions - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/subscriptions/list-subscriptions
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:06.855342Z'
content_hash: fbac2eed523c5e2e8fb0947a6ae1c9d20951db8edd71ef537c2fb5f2eb458f22
breadcrumbs: []
parent: null
order: 620
license: null
---

Subscriptions

# List Subscriptions <a id="page-title"></a>

List subscriptions.
**Scopes**: `subscriptions:read` `subscriptions:write`
GET
/
v1
/
subscriptions
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.subscriptions.iter_list(
    page=1,
    limit=10,
    sorting=['-started_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.subscriptions.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "-started_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/subscriptions/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/subscriptions/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/subscriptions/",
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

	url := "https://api.polar.sh/v1/subscriptions/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/subscriptions/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/subscriptions/")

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
      "metadata": {},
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
        "trial_payment_setup_required": true,
        "catalog_id": "<string>",
        "is_current": true,
        "external_id": "ext_1337",
        "metadata": {},
        "is_deletable": true,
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
            "organization_id": "<string>",
            "external_id": "ext_1337",
            "metadata": {},
            "visibility": "draft",
            "catalog_id": "<string>",
            "is_current": true,
            "properties": {
              "note": "<string>"
            },
            "visibility_configurable": true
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
        "attached_custom_fields": [
          {
            "custom_field_id": "<string>",
            "custom_field": {
              "created_at": "2026-01-01T00:00:00.000000Z",
              "modified_at": "2026-01-01T00:00:00.000000Z",
              "id": "<string>",
              "metadata": {},
              "type": "text",
              "slug": "<string>",
              "name": "<string>",
              "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
              "catalog_id": "<string>",
              "is_current": true,
              "properties": {
                "form_label": "<string>",
                "form_help_text": "<string>",
                "form_placeholder": "<string>",
                "textarea": true,
                "min_length": 1073741823,
                "max_length": 1073741823
              }
            },
            "order": 123,
            "required": true
          }
        ]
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
      "meters": [
        {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "consumed_units": 25,
          "credited_units": 100,
          "amount": 0,
          "meter_id": "d498a884-e2cd-4d3e-8002-f536468a8b22",
          "meter": {
            "external_id": "ext_1337",
            "metadata": {},
            "created_at": "2026-01-01T00:00:00.000000Z",
            "modified_at": "2026-01-01T00:00:00.000000Z",
            "id": "<string>",
            "name": "<string>",
            "unit": "scalar",
            "filter": {
              "conjunction": "and",
              "clauses": [
                {
                  "property": "<string>",
                  "operator": "eq",
                  "value": "<string>"
                }
              ]
            },
            "aggregation": {
              "func": "count"
            },
            "organization_id": "<string>",
            "catalog_id": "<string>",
            "is_current": true,
            "custom_label": "<string>",
            "custom_multiplier": 123,
            "archived_at": "2026-01-01T00:00:00.000000Z"
          }
        }
      ],
      "pending_update": {
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "applies_at": "2026-01-01T00:00:00.000000Z",
        "product_id": "<string>",
        "seats": 123,
        "units": 123,
        "discount_id": "<string>",
        "discount_unset": true
      },
      "past_due_at": "2026-01-01T00:00:00.000000Z",
      "seats": 123,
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
subscriptions:read
pat
subscriptions:write
pat
subscriptions:read
oat
subscriptions:write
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
discount_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by discount ID.
The discount ID.
active
boolean | null
deprecated
Filter by active or inactive subscription.
status
enum\<string\>
enum\<string\>\[\]
Filter by subscription status.
Available options
:
`incomplete`
,
`incomplete_expired`
,
`trialing`
,
`active`
,
`past_due`
,
`canceled`
,
`unpaid`
,
`paused`
,
`trial_ended`
cancel_at_period_end
boolean | null
Filter by subscriptions that are set to cancel at period end.
customer_cancellation_reason
enum\<string\>
enum\<string\>\[\]
Filter by customer cancellation reason.
Available options
:
`customer_service`
,
`low_quality`
,
`missing_features`
,
`switched_service`
,
`too_complex`
,
`too_expensive`
,
`unused`
,
`other`
canceled_at_after
string\<date-time\> | null
Filter by cancellation date (after or equal to).
canceled_at_before
string\<date-time\> | null
Filter by cancellation date (before or equal to).
started_after
string\<date-time\> | null
Only include subscriptions started after this date.
started_before
string\<date-time\> | null
Only include subscriptions started before this date.
query
string | null
Filter by customer name, email or external ID, or a subscription or customer ID.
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
`customer`
,
`-customer`
,
`status`
,
`-status`
,
`started_at`
,
`-started_at`
,
`current_period_end`
,
`-current_period_end`
,
`ended_at`
,
`-ended_at`
,
`ends_at`
,
`-ends_at`
,
`amount`
,
`-amount`
,
`product`
,
`-product`
,
`discount`
,
`-discount`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
items
Subscription · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
