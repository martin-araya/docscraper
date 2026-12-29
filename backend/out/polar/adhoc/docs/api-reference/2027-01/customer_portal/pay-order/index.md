---
title: Pay Order - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/pay-order
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:05.933453Z'
content_hash: fbe2cedc8f5e3eba408f99fe1d36b75046dce1507c157123e5e474e4a3edb749
breadcrumbs: []
parent: null
order: 732
license: null
---

Orders

# Pay Order <a id="page-title"></a>

Submit payment for an order for asynchronous settlement.
PATCH
/
v1
/
customer-portal
/
orders
/
{id}
/
pay
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.orders.pay(
    '00000000-0000-4000-8000-000000000000',
    payment_method_id='00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.orders.pay(
  "00000000-0000-4000-8000-000000000000",
  {
    "payment_method_id": "00000000-0000-4000-8000-000000000000"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/customer-portal/orders/{id}/pay \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "payment_method_id": "<string>",
  "billing_name": "<string>",
  "tax_id": "<string>",
  "discount_code": "<string>"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    payment_method_id: '<string>',
    billing_name: '<string>',
    tax_id: '<string>',
    discount_code: '<string>'
  })
};

fetch('https://api.polar.sh/v1/customer-portal/orders/{id}/pay', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/orders/{id}/pay",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'payment_method_id' => '<string>',
    'billing_name' => '<string>',
    'tax_id' => '<string>',
    'discount_code' => '<string>'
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

	url := "https://api.polar.sh/v1/customer-portal/orders/{id}/pay"

	payload := strings.NewReader("{\n  \"payment_method_id\": \"<string>\",\n  \"billing_name\": \"<string>\",\n  \"tax_id\": \"<string>\",\n  \"discount_code\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/customer-portal/orders/{id}/pay")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"payment_method_id\": \"<string>\",\n  \"billing_name\": \"<string>\",\n  \"tax_id\": \"<string>\",\n  \"discount_code\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/orders/{id}/pay")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"payment_method_id\": \"<string>\",\n  \"billing_name\": \"<string>\",\n  \"tax_id\": \"<string>\",\n  \"discount_code\": \"<string>\"\n}"

response = http.request(request)
puts response.read_body
```
202
402
404
409
422
429

```json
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
```

```json
{
  "error": "PaymentError",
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
  "error": "OrderNotEligibleForRetry",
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

```json
{
  "error": "ManualRetryLimitExceeded",
  "detail": "<string>"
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
customer_portal:write
customer\_session
customer_portal:write
member\_session

#### Path Parameters
id
string\<uuid4\>
required

The order ID.
#### Body
application/json

payment_method_id
string\<uuid4\>
required
billing_name
string | null
The name of the customer that should appear on the invoice.
billing_address
AddressInput · object
The address of the customer that should appear on the invoice. Address fields used for tax calculation can only be updated on draft orders.
> **Show child attributes**
tax_id
string | null

Tax ID for the billing address on a draft order. Set to null to remove it.
discount_code
string | null
Discount code to apply to the draft order. Set to null to remove it.
#### Response
202
application/json

Successful Response
id
string\<uuid4\>
required
The ID of the object.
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
status
enum\<string\>
required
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
Example:
`"paid"`
paid
boolean
required
Whether the order has been paid for.
Example:
`true`
subtotal_amount
integer
required
Amount in cents, before discounts and taxes.
Example:
`10000`
discount_amount
integer
required
Discount amount in cents.
Example:
`1000`
net_amount
integer
required
Amount in cents, after discounts but before taxes.
Example:
`9000`
tax_amount
integer
required
Sales tax amount in cents.
Example:
`720`
tax_behavior
enum\<string\> | null
required
Tax behavior of the order. `inclusive` means the price includes tax, `exclusive` means tax is added on top. `null` if tax was not calculated.
Available options
:
`inclusive`
,
`exclusive`
total_amount
integer
required
Amount in cents, after discounts and taxes.
Example:
`9720`
applied_balance_amount
integer
required
Customer's balance amount applied to this invoice. Can increase the total amount paid, if the customer has a negative balance,  or decrease it, if the customer has a positive balance.Amount in cents.
Example:
`0`
due_amount
integer
required
Amount in cents that is due for this order.
Example:
`0`
refunded_amount
integer
required
Amount refunded in cents.
Example:
`0`
refunded_tax_amount
integer
required
Sales tax refunded in cents.
Example:
`0`
currency
string
required
Example:
`"usd"`
billing_reason
enum\<string\>
required
Available options
:
`purchase`
,
`subscription_create`
,
`subscription_cycle`
,
`subscription_update`
,
`subscription_meter_cycle`
billing_name
string | null
required
The name of the customer that should appear on the invoice.
billing_address
Address · object | null
required
> **Show child attributes**
tax_id
Tax Id · object | null
required

> **Show child attributes**
invoice_number
string | null
required

The invoice number associated with this order. `null` while the order is in `draft` status; assigned at finalize.
is_invoice_generated
boolean
required
Whether an invoice has been generated for this order.
receipt_number
string | null
required
The receipt number for this order. Set once the order is paid for organizations with receipts enabled. When set, a downloadable receipt PDF can be obtained via the receipt endpoint.
units
integer | null
required
Number of units purchased (for unit-based pricing).
customer_id
string\<uuid4\>
required
product_id
string\<uuid4\> | null
required
discount_id
string\<uuid4\> | null
required
subscription_id
string\<uuid4\> | null
required
checkout_id
string\<uuid4\> | null
required
product
CustomerOrderProduct · object | null
required
> **Show child attributes**
subscription
CustomerOrderSubscription · object | null
required

> **Show child attributes**
items
OrderItemSchema · object\[\]
required

Line items composing the order.
> **Show child attributes**
description
string
required

A summary description of the order.
Example:
`"Pro Plan"`
is_payment_required
boolean
required
Whether the order has a positive amount due after discounts, taxes, and applied balance.
is_payment_setup_required
boolean
required
Whether a payment method must be set up for future subscription charges, even if the order has no amount due.
payment_processor_metadata
Payment Processor Metadata · object
required
> **Show child attributes**
refundable_amount
integer
required
read-only

Amount in cents that can still be refunded (net, before taxes). Accounts for any applied customer balance and previous refunds.
Example:
`9000`
refundable_tax_amount
integer
required
read-only
Sales tax in cents that would be refunded if the full refundable amount is refunded.
Example:
`720`
seats
integer | null
Number of seats purchased (for seat-based one-time orders).
next_payment_attempt_at
string\<date-time\> | null
When the next automatic payment retry is scheduled. `null` if the order is not in dunning or all retries have been exhausted.
Example:
`"2026-01-01T00:00:00.000000Z"`
