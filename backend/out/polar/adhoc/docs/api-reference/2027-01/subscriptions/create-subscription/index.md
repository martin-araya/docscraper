---
title: Create Subscription - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/subscriptions/create-subscription
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:57.214207Z'
content_hash: 7f9c34ff4fb0a82024bd07fc37e9c712f68fbaefab3980ca138cc609c604dbb2
breadcrumbs: []
parent: null
order: 621
license: null
---

Subscriptions

# Create Subscription <a id="page-title"></a>

Create a subscription programmatically.
Supports free products and paid products with a trial that does not require
upfront payment setup. Paid subscriptions start with the product’s configured
trial period. For other paid products, use the checkout flow.
Reference the customer by Polar ID or external ID. Reference the product by
Polar ID, or by external ID together with an external customer ID.
No initial order will be created and no confirmation email will be sent.
**Scopes**: `subscriptions:write`
POST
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

response = polar.subscriptions.create(
    product_id='d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    customer_id='992fae2a-2a17-4b7a-8d9e-e287cf90131b',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.subscriptions.create(
  {
    "product_id": "d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23",
    "customer_id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/subscriptions/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "product_id": "d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23",
  "customer_id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
  "metadata": {}
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    product_id: 'd8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    customer_id: '992fae2a-2a17-4b7a-8d9e-e287cf90131b',
    metadata: {}
  })
};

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
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'product_id' => 'd8dd2de1-21b7-4a41-8bc3-ce909c0cfe23',
    'customer_id' => '992fae2a-2a17-4b7a-8d9e-e287cf90131b',
    'metadata' => [

    ]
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

	url := "https://api.polar.sh/v1/subscriptions/"

	payload := strings.NewReader("{\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"customer_id\": \"992fae2a-2a17-4b7a-8d9e-e287cf90131b\",\n  \"metadata\": {}\n}")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/subscriptions/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"customer_id\": \"992fae2a-2a17-4b7a-8d9e-e287cf90131b\",\n  \"metadata\": {}\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/subscriptions/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"product_id\": \"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23\",\n  \"customer_id\": \"992fae2a-2a17-4b7a-8d9e-e287cf90131b\",\n  \"metadata\": {}\n}"

response = http.request(request)
puts response.read_body
```
201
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
  "error": "AlreadyActiveSubscription",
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

#### Body
application/json

Create a subscription for an existing customer.
product_id
string\<uuid4\>
required
The ID of the recurring product to subscribe to. Must be a free product or have a trial with no upfront payment setup required. Otherwise, the customer should go through a checkout flow.
Example:
`"d8dd2de1-21b7-4a41-8bc3-ce909c0cfe23"`
customer_id
string\<uuid4\>
required
The ID of the customer to create the subscription for.
Example:
`"992fae2a-2a17-4b7a-8d9e-e287cf90131b"`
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
currency
enum\<string\>

The currency of the subscription. The product must have a free price in this currency or have a trial with no upfront payment setup required. If not set, the organization's default currency is used.
Available options
:
`aed`
,
`all`
,
`amd`
,
`aoa`
,
`ars`
,
`aud`
,
`awg`
,
`azn`
,
`bam`
,
`bbd`
,
`bdt`
,
`bif`
,
`bmd`
,
`bnd`
,
`bob`
,
`brl`
,
`bsd`
,
`bwp`
,
`bzd`
,
`cad`
,
`cdf`
,
`chf`
,
`clp`
,
`cny`
,
`cop`
,
`crc`
,
`cve`
,
`czk`
,
`djf`
,
`dkk`
,
`dop`
,
`dzd`
,
`egp`
,
`etb`
,
`eur`
,
`fjd`
,
`fkp`
,
`gbp`
,
`gel`
,
`gip`
,
`gmd`
,
`gnf`
,
`gtq`
,
`gyd`
,
`hkd`
,
`hnl`
,
`htg`
,
`huf`
,
`idr`
,
`ils`
,
`inr`
,
`isk`
,
`jmd`
,
`jpy`
,
`kes`
,
`kgs`
,
`khr`
,
`kmf`
,
`krw`
,
`kyd`
,
`kzt`
,
`lak`
,
`lkr`
,
`lrd`
,
`lsl`
,
`mad`
,
`mdl`
,
`mga`
,
`mkd`
,
`mnt`
,
`mop`
,
`mur`
,
`mvr`
,
`mwk`
,
`mxn`
,
`myr`
,
`mzn`
,
`nad`
,
`ngn`
,
`nio`
,
`nok`
,
`npr`
,
`nzd`
,
`pab`
,
`pen`
,
`pgk`
,
`php`
,
`pkr`
,
`pln`
,
`pyg`
,
`qar`
,
`ron`
,
`rsd`
,
`rwf`
,
`sar`
,
`sbd`
,
`scr`
,
`sek`
,
`sgd`
,
`shp`
,
`sos`
,
`srd`
,
`szl`
,
`thb`
,
`tjs`
,
`top`
,
`try`
,
`ttd`
,
`twd`
,
`tzs`
,
`uah`
,
`ugx`
,
`usd`
,
`uyu`
,
`uzs`
,
`vnd`
,
`vuv`
,
`wst`
,
`xaf`
,
`xcd`
,
`xcg`
,
`xof`
,
`xpf`
,
`yer`
,
`zar`
,
`zmw`
#### Response
201
application/json

Subscription created.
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
