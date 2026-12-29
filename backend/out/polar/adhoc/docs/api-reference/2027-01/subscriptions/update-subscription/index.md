---
title: Update Subscription - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/subscriptions/update-subscription
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:21.844195Z'
content_hash: 94df95013f6cbefa610faa51a4e3f3d4ca22c9c8b5e8ee003b364d161ea251c8
breadcrumbs: []
parent: null
order: 622
license: null
---

Subscriptions

# Update Subscription <a id="page-title"></a>

Update a subscription.
**Scopes**: `subscriptions:write`
PATCH
/
v1
/
subscriptions
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.subscriptions.update(
    '00000000-0000-4000-8000-000000000000',
    product_id='d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    external_product_id='ext_1337',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.subscriptions.update(
  "00000000-0000-4000-8000-000000000000",
  {
    "product_id": "d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23",
    "external_product_id": "ext_1337"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/subscriptions/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "metadata": {},
  "product_id": "d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23",
  "external_product_id": "ext_1337",
  "discount_id": "<string>",
  "trial_end": "2026-01-01T00:00:00.000000Z"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    metadata: {},
    product_id: 'd8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    external_product_id: 'ext_1337',
    discount_id: '<string>',
    trial_end: '2026-01-01T00:00:00.000000Z'
  })
};

fetch('https://api.polar.sh/v1/subscriptions/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/subscriptions/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'metadata' => [

    ],
    'product_id' => 'd8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    'external_product_id' => 'ext_1337',
    'discount_id' => '<string>',
    'trial_end' => '2026-01-01T00:00:00.000000Z'
  ]),
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>",
    "Content-Type: application/json"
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
	"strings"
	"net/http"
	"io"
)

func main() {

	url := "https://api.polar.sh/v1/subscriptions/{id}"

	payload := strings.NewReader("{\n  \"metadata\": {},\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"external_product_id\": \"ext_1337\",\n  \"discount_id\": \"<string>\",\n  \"trial_end\": \"2026-01-01T00:00:00.000000Z\"\n}")

	req, _ := http.NewRequest("PATCH", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/subscriptions/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"metadata\": {},\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"external_product_id\": \"ext_1337\",\n  \"discount_id\": \"<string>\",\n  \"trial_end\": \"2026-01-01T00:00:00.000000Z\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/subscriptions/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"metadata\": {},\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"external_product_id\": \"ext_1337\",\n  \"discount_id\": \"<string>\",\n  \"trial_end\": \"2026-01-01T00:00:00.000000Z\"\n}"

response = http.request(request)
puts response.read_body
```
200
402
403
404
409
422

```json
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
```

```json
{
  "error": "PaymentFailed",
  "detail": "<string>"
}
```

```json
{
  "error": "AlreadyCanceledSubscription",
  "detail": "<string>"
}
```

```json
{
  "error": "ResourceNotFound",
  "detail": "<string>"
}
```

```json
{
  "error": "SubscriptionLocked",
  "detail": "<string>"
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
subscriptions:write
pat
subscriptions:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The subscription ID.
#### Body
application/json

metadata
Metadata · object
Key-value object allowing you to store additional information.
The key must be a string with a maximum length of 40 characters.
The value must be either:
- A string with a maximum length of 500 characters
- An integer
- A floating-point number
- A boolean

You can store up to 50 key-value pairs.
> **Show child attributes**
product_id
string\<uuid4\>

Update subscription to another product.
Example:
`"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23"`
external_product_id
string
Update subscription to another product, referenced by its ID in your system. Resolves to the current version of the product. Can't be combined with `product_id`.
Pattern: 
`^[A-Za-z0-9][A-Za-z0-9._:-]*$`
Example:
`"ext_1337"`
proration_behavior
enum\<string\>
string
Determine how to handle the proration billing. If not provided, will use the default organization setting.
Available options
:
`invoice`
,
`prorate`
,
`next_period`
,
`reset`
discount_id
string\<uuid4\> | null
Update the subscription to apply a new discount. If set to `null`, the discount will be removed. The change will be applied on the next billing cycle.
trial_end
string\<date-time\>
string
Set or extend the trial period of the subscription. If set to `now`, the trial will end immediately and the first billing cycle will be charged synchronously. The subscription remains trialing if the payment fails.
Example:
`"2026-01-01T00:00:00.000000Z"`
#### Response
200
application/json

Subscription updated.
created_at
string\<date-time\>
required
Creation timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
modified_at
string\<date-time\> | null
required
Last modification timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
id
string\<uuid4\>
required
The ID of the object.
amount
integer
required
The amount of the subscription.
Example:
`10000`
currency
string
required
The currency of the subscription.
Example:
`"usd"`
recurring_interval
enum\<string\>
required
The interval at which the subscription recurs.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
Example:
`"month"`
recurring_interval_count
integer
required
Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on.
status
enum\<string\>
required
The status of the subscription.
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
Example:
`"active"`
current_period_start
string\<date-time\>
required
The start timestamp of the current billing period.
Example:
`"2026-01-01T00:00:00.000000Z"`
current_period_end
string\<date-time\>
required
The end timestamp of the current billing period.
Example:
`"2026-01-01T00:00:00.000000Z"`
current_meter_period_start
string\<date-time\> | null
required
The start timestamp of the current meter period, if the product has a meter cycle set. Metered credits are granted and overage is settled on this cadence.
Example:
`"2026-01-01T00:00:00.000000Z"`
current_meter_period_end
string\<date-time\> | null
required
The end timestamp of the current meter period, if the product has a meter cycle set. This is when credits next renew.
Example:
`"2026-01-01T00:00:00.000000Z"`
trial_start
string\<date-time\> | null
required
The start timestamp of the trial period, if any.
Example:
`"2026-01-01T00:00:00.000000Z"`
trial_end
string\<date-time\> | null
required
The end timestamp of the trial period, if any.
Example:
`"2026-01-01T00:00:00.000000Z"`
cancel_at_period_end
boolean
required
Whether the subscription will be canceled at the end of the current period.
canceled_at
string\<date-time\> | null
required
The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`.
Example:
`"2026-01-01T00:00:00.000000Z"`
started_at
string\<date-time\>
required
The timestamp when the subscription started.
Example:
`"2026-01-01T00:00:00.000000Z"`
ends_at
string\<date-time\> | null
required
The timestamp when the subscription will end.
Example:
`"2026-01-01T00:00:00.000000Z"`
ended_at
string\<date-time\> | null
required
The timestamp when the subscription ended.
Example:
`"2026-01-01T00:00:00.000000Z"`
pause_at_period_end
boolean
required
Whether the subscription will be paused at the end of the current period.
paused_at
string\<date-time\> | null
required
The timestamp when the subscription was paused.
Example:
`"2026-01-01T00:00:00.000000Z"`
resumes_at
string\<date-time\> | null
required
The timestamp when a paused subscription is scheduled to automatically resume, if set.
Example:
`"2026-01-01T00:00:00.000000Z"`
customer_id
string\<uuid4\>
required
The ID of the subscribed customer.
product_id
string\<uuid4\>
required
The ID of the subscribed product.
discount_id
string\<uuid4\> | null
required
The ID of the applied discount, if any.
checkout_id
string\<uuid4\> | null
required
units
integer | null
required
The number of units for unit-based subscriptions. None for non-unit subscriptions.
customer_cancellation_reason
enum\<string\> | null
required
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
customer_cancellation_comment
string | null
required
metadata
object
required
> **Show child attributes**
customer
SubscriptionCustomer · object
required

> **Show child attributes**
product
Product · object
required

A product.
> **Show child attributes**
discount
DiscountFixedOnceForeverDurationBase · object
required

> **Show child attributes**
prices
(ProductPriceFixed · object | ProductPriceCustom · object | ProductPriceSeatBased · object | ProductPriceUnitBased · object | ProductPriceMeteredUnit · object | ProductPriceMeteredTiers · object)\[\]
required

List of enabled prices for the subscription.
A fixed price for a product.
> **Show child attributes**
meters
SubscriptionMeter · object\[\]
required

List of meters associated with the subscription.
> **Show child attributes**
pending_update
PendingSubscriptionUpdate · object | null
required

Pending subscription update that will be applied at the beginning of the next period. If `null`, there is no pending update.
> **Show child attributes**
past_due_at
string\<date-time\> | null

The timestamp when the subscription entered `past_due` status.
Example:
`"2026-01-01T00:00:00.000000Z"`
seats
integer | null
The number of seats for seat-based subscriptions. None for non-seat subscriptions.
custom_field_data
Custom Field Data · object
Key-value object storing custom field values.
> **Show child attributes**
