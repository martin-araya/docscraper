---
title: Update Checkout Link - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/checkout-links/update-checkout-link
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:25.097681Z'
content_hash: 61543260da0ddecdb1cb0840be1028bf5a1199fd8072d8174966ea2f7645229f
breadcrumbs: []
parent: null
order: 600
license: null
---

Checkout Links

# Update Checkout Link <a id="page-title"></a>

Update a checkout link.
**Scopes**: `checkout_links:write`
PATCH
/
v1
/
checkout-links
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.checkout_links.update(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.checkoutLinks.update(
  "00000000-0000-4000-8000-000000000000",
  {},
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/checkout-links/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "trial_interval_count": 500,
  "metadata": {},
  "trial_payment_setup_required": true,
  "products": [
    "<string>"
  ],
  "label": "<string>",
  "allow_discount_codes": true,
  "require_billing_address": true,
  "discount_id": "<string>",
  "seats": 5000,
  "units": 1073741824,
  "success_url": "<string>",
  "return_url": "<string>"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    trial_interval_count: 500,
    metadata: {},
    trial_payment_setup_required: true,
    products: ['<string>'],
    label: '<string>',
    allow_discount_codes: true,
    require_billing_address: true,
    discount_id: '<string>',
    seats: 5000,
    units: 1073741824,
    success_url: '<string>',
    return_url: '<string>'
  })
};

fetch('https://api.polar.sh/v1/checkout-links/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/checkout-links/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'trial_interval_count' => 500,
    'metadata' => [

    ],
    'trial_payment_setup_required' => true,
    'products' => [
        '<string>'
    ],
    'label' => '<string>',
    'allow_discount_codes' => true,
    'require_billing_address' => true,
    'discount_id' => '<string>',
    'seats' => 5000,
    'units' => 1073741824,
    'success_url' => '<string>',
    'return_url' => '<string>'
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

	url := "https://api.polar.sh/v1/checkout-links/{id}"

	payload := strings.NewReader("{\n  \"trial_interval_count\": 500,\n  \"metadata\": {},\n  \"trial_payment_setup_required\": true,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"label\": \"<string>\",\n  \"allow_discount_codes\": true,\n  \"require_billing_address\": true,\n  \"discount_id\": \"<string>\",\n  \"seats\": 5000,\n  \"units\": 1073741824,\n  \"success_url\": \"<string>\",\n  \"return_url\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/checkout-links/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"trial_interval_count\": 500,\n  \"metadata\": {},\n  \"trial_payment_setup_required\": true,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"label\": \"<string>\",\n  \"allow_discount_codes\": true,\n  \"require_billing_address\": true,\n  \"discount_id\": \"<string>\",\n  \"seats\": 5000,\n  \"units\": 1073741824,\n  \"success_url\": \"<string>\",\n  \"return_url\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/checkout-links/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"trial_interval_count\": 500,\n  \"metadata\": {},\n  \"trial_payment_setup_required\": true,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"label\": \"<string>\",\n  \"allow_discount_codes\": true,\n  \"require_billing_address\": true,\n  \"discount_id\": \"<string>\",\n  \"seats\": 5000,\n  \"units\": 1073741824,\n  \"success_url\": \"<string>\",\n  \"return_url\": \"<string>\"\n}"

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "id": "<string>",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "trial_interval": "day",
  "trial_interval_count": 123,
  "metadata": {},
  "payment_processor": "stripe",
  "trial_payment_setup_required": true,
  "client_secret": "<string>",
  "success_url": "<string>",
  "return_url": "<string>",
  "label": "<string>",
  "allow_discount_codes": true,
  "require_billing_address": true,
  "discount_id": "<string>",
  "seats": 123,
  "units": 123,
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "products": [
    {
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
  "url": "<string>"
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
checkout_links:write
pat
checkout_links:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The checkout link ID.
#### Body
application/json

Schema to update an existing checkout link.
trial_interval
enum\<string\> | null
The interval unit for the trial period.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
trial_interval_count
integer | null
The number of interval units for the trial period.
Required range
: 
`1 <= x <= 1000`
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
trial_payment_setup_required
boolean | null

Whether customers must provide a payment method to start a trial. If `false`, customers can start a trial without entering payment details. If `null`, the product's setting is used.
products
string\<uuid4\>\[\]
List of products that will be available to select at checkout.
Minimum array length
: 
`1`
label
string | null
allow_discount_codes
boolean
Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it.
require_billing_address
boolean
Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting.
discount_id
string\<uuid4\> | null
ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored.
seats
integer | null
Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored.
Required range
: 
`1 <= x <= 10000`
units
integer | null
Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored.
Required range
: 
`1 <= x <= 2147483647`
success_url
string\<uri\> | null
URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id.
Required string length
: 
`1 - 2083`
return_url
string\<uri\> | null
When set, a back button will be shown in the checkout to return to this URL.
Required string length
: 
`1 - 2083`
#### Response
200
application/json

Checkout link updated.
Checkout link data.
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
trial_interval
enum\<string\> | null
required
The interval unit for the trial period.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
trial_interval_count
integer | null
required
The number of interval units for the trial period.
metadata
object
required
> **Show child attributes**
payment_processor
enum\<string\>
required

Payment processor used.
Available options
:
`stripe`
trial_payment_setup_required
boolean | null
required
Whether customers must provide a payment method to start a trial. If `false`, customers can start a trial without entering payment details. If `null`, the product's setting is used.
client_secret
string
required
Client secret used to access the checkout link.
success_url
string | null
required
URL where the customer will be redirected after a successful payment.
return_url
string | null
required
When set, a back button will be shown in the checkout to return to this URL.
label
string | null
required
Optional label to distinguish links internally
allow_discount_codes
boolean
required
Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it.
require_billing_address
boolean
required
Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting.
discount_id
string\<uuid4\> | null
required
ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored.
seats
integer | null
required
Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored.
units
integer | null
required
Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored.
organization_id
string\<uuid4\>
required
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
products
CheckoutLinkProduct · object\[\]
required
> **Show child attributes**
discount
DiscountFixedOnceForeverDurationBase · object
required

> **Show child attributes**
url
string
required
read-only
