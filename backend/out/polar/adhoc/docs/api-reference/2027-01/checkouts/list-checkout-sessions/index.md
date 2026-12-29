---
title: List Checkout Sessions - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/checkouts/list-checkout-sessions
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:19.600086Z'
content_hash: a818a9fdc1881b4ea01c6e14beb2b6a080b5fa918d5c59808f53c9802b571884
breadcrumbs: []
parent: null
order: 592
license: null
---

Checkout

# List Checkout Sessions <a id="page-title"></a>

List checkout sessions.
**Scopes**: `checkouts:read` `checkouts:write`
GET
/
v1
/
checkouts
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.checkouts.iter_list(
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

for await (const item of polar.checkouts.iterList(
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
  --url https://api.polar.sh/v1/checkouts/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/checkouts/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/checkouts/",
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

	url := "https://api.polar.sh/v1/checkouts/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/checkouts/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/checkouts/")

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
      "payment_processor": "stripe",
      "status": "open",
      "client_secret": "<string>",
      "url": "<string>",
      "expires_at": "2026-01-01T00:00:00.000000Z",
      "success_url": "<string>",
      "return_url": "<string>",
      "embed_origin": "<string>",
      "amount": 123,
      "units": 123,
      "min_units": 123,
      "max_units": 123,
      "discount_amount": 123,
      "net_amount": 123,
      "tax_amount": 123,
      "tax_behavior": "inclusive",
      "total_amount": 123,
      "currency": "<string>",
      "allow_trial": true,
      "active_trial_interval": "day",
      "active_trial_interval_count": 123,
      "trial_end": "2026-01-01T00:00:00.000000Z",
      "organization_id": "<string>",
      "product_id": "<string>",
      "discount_id": "<string>",
      "allow_discount_codes": true,
      "require_billing_address": true,
      "is_discount_applicable": true,
      "is_free_product_price": true,
      "is_payment_required": true,
      "is_payment_setup_required": true,
      "is_payment_form_required": true,
      "customer_id": "<string>",
      "is_business_customer": true,
      "customer_name": "<string>",
      "customer_email": "<string>",
      "customer_ip_address": "<string>",
      "customer_billing_name": "<string>",
      "customer_billing_address": {
        "country": "US",
        "line1": "<string>",
        "line2": "<string>",
        "postal_code": "<string>",
        "city": "<string>",
        "state": "<string>"
      },
      "customer_tax_id": "<string>",
      "payment_method_type": "<string>",
      "payment_processor_metadata": {},
      "billing_address_fields": {
        "country": "required",
        "state": "required",
        "city": "required",
        "postal_code": "required",
        "line1": "required",
        "line2": "required"
      },
      "trial_interval": "day",
      "trial_interval_count": 123,
      "metadata": {},
      "external_customer_id": "<string>",
      "products": [
        {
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
          "is_current": true,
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
          ]
        }
      ],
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
        "catalog_id": "<string>",
        "is_current": true,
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
        ]
      },
      "product_price": {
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
      },
      "prices": {},
      "discount": {
        "duration": "once",
        "type": "fixed",
        "amounts": {
          "eur": 900,
          "usd": 1000
        },
        "id": "<string>",
        "name": "<string>",
        "code": "<string>"
      },
      "subscription_id": "<string>",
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
      ],
      "customer_metadata": {},
      "custom_field_data": {},
      "seats": 123,
      "min_seats": 123,
      "max_seats": 123,
      "locale": "<string>"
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
checkouts:read
pat
checkouts:write
pat
checkouts:read
oat
checkouts:write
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
status
enum\<string\>
enum\<string\>\[\]
Filter by checkout session status.
Available options
:
`open`
,
`expired`
,
`confirmed`
,
`succeeded`
,
`failed`
query
string | null
Filter by customer email.
created_after
string\<date-time\> | null
Only include checkout sessions created after this date.
created_before
string\<date-time\> | null
Only include checkout sessions created before this date.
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
`expires_at`
,
`-expires_at`
,
`status`
,
`-status`
#### Response
200
application/json

Successful Response
items
Checkout · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
