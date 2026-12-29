---
title: Create Product - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/products/create-product
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:56.838390Z'
content_hash: e6515bcc7d2ec9d2e6d842f30c0fbfb8f796a8203b589af6078f6e502868464c
breadcrumbs: []
parent: null
order: 647
license: null
---

Products

# Create Product <a id="page-title"></a>

Create a product.
**Scopes**: `products:write`
POST
/
v1
/
products
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.products.create(
    external_id='ext_1337',
    name='string',
    prices=[{'amount_type': 'fixed', 'price_amount': 0}],
    trial_payment_setup_required=True,
    recurring_interval='day',
    recurring_interval_count=1,
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.products.create(
  {
    "external_id": "ext_1337",
    "name": "string",
    "prices": [
      {
        "amount_type": "fixed",
        "price_amount": 0
      }
    ],
    "trial_payment_setup_required": true,
    "recurring_interval": "day",
    "recurring_interval_count": 1
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/products/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "<string>",
  "prices": [
    {
      "amount_type": "fixed",
      "price_amount": 1,
      "price_currency": "usd"
    }
  ],
  "external_id": "ext_1337",
  "metadata": {},
  "description": "<string>",
  "visibility": "public",
  "medias": [
    "<string>"
  ],
  "attached_custom_fields": [
    {
      "custom_field_id": "<string>",
      "required": true
    }
  ],
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "trial_interval_count": 500,
  "trial_payment_setup_required": true,
  "recurring_interval_count": 1,
  "meter_interval_count": 500
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: '<string>',
    prices: [{amount_type: 'fixed', price_amount: 1, price_currency: 'usd'}],
    external_id: 'ext_1337',
    metadata: {},
    description: '<string>',
    visibility: 'public',
    medias: ['<string>'],
    attached_custom_fields: [{custom_field_id: '<string>', required: true}],
    organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    trial_interval_count: 500,
    trial_payment_setup_required: true,
    recurring_interval_count: 1,
    meter_interval_count: 500
  })
};

fetch('https://api.polar.sh/v1/products/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/products/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => '<string>',
    'prices' => [
        [
                'amount_type' => 'fixed',
                'price_amount' => 1,
                'price_currency' => 'usd'
        ]
    ],
    'external_id' => 'ext_1337',
    'metadata' => [

    ],
    'description' => '<string>',
    'visibility' => 'public',
    'medias' => [
        '<string>'
    ],
    'attached_custom_fields' => [
        [
                'custom_field_id' => '<string>',
                'required' => true
        ]
    ],
    'organization_id' => '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    'trial_interval_count' => 500,
    'trial_payment_setup_required' => true,
    'recurring_interval_count' => 1,
    'meter_interval_count' => 500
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

	url := "https://api.polar.sh/v1/products/"

	payload := strings.NewReader("{\n  \"name\": \"<string>\",\n  \"prices\": [\n    {\n      \"amount_type\": \"fixed\",\n      \"price_amount\": 1,\n      \"price_currency\": \"usd\"\n    }\n  ],\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"visibility\": \"public\",\n  \"medias\": [\n    \"<string>\"\n  ],\n  \"attached_custom_fields\": [\n    {\n      \"custom_field_id\": \"<string>\",\n      \"required\": true\n    }\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"trial_interval_count\": 500,\n  \"trial_payment_setup_required\": true,\n  \"recurring_interval_count\": 1,\n  \"meter_interval_count\": 500\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/products/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"<string>\",\n  \"prices\": [\n    {\n      \"amount_type\": \"fixed\",\n      \"price_amount\": 1,\n      \"price_currency\": \"usd\"\n    }\n  ],\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"visibility\": \"public\",\n  \"medias\": [\n    \"<string>\"\n  ],\n  \"attached_custom_fields\": [\n    {\n      \"custom_field_id\": \"<string>\",\n      \"required\": true\n    }\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"trial_interval_count\": 500,\n  \"trial_payment_setup_required\": true,\n  \"recurring_interval_count\": 1,\n  \"meter_interval_count\": 500\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/products/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"<string>\",\n  \"prices\": [\n    {\n      \"amount_type\": \"fixed\",\n      \"price_amount\": 1,\n      \"price_currency\": \"usd\"\n    }\n  ],\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"visibility\": \"public\",\n  \"medias\": [\n    \"<string>\"\n  ],\n  \"attached_custom_fields\": [\n    {\n      \"custom_field_id\": \"<string>\",\n      \"required\": true\n    }\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"trial_interval_count\": 500,\n  \"trial_payment_setup_required\": true,\n  \"recurring_interval_count\": 1,\n  \"meter_interval_count\": 500\n}"

response = http.request(request)
puts response.read_body
```
201
403
422

```json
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
}
```

```json
{
  "error": "NotPermitted",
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
products:write
pat
products:write
oat

#### Body
application/json

name
string
required
The name of the product.
Required string length
: 
`3 - 64`
prices
(ProductPriceFixedCreate · object | ProductPriceCustomCreate · object | ProductPriceSeatBasedCreate · object | ProductPriceUnitBasedCreate · object | ProductPriceMeteredUnitCreate · object | ProductPriceMeteredTiersCreate · object)\[\]
required
List of available prices for this product. It may combine at most one fixed price with one seat-based price (billed as `fixed + seat_charge`), or contain a single custom or free price, plus any number of metered prices. A free price cannot be combined with other prices, and a custom price cannot be combined with a fixed or seat-based price. Metered prices are not supported on one-time purchase products.
Minimum array length
: 
`1`
Schema to create a fixed price.
> **Show child attributes**
recurring_interval
enum\<string\>
required

The recurring interval of the product.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
external_id
string
An ID from your own system to reference this resource. It must be unique within the organization for this type of resource. It must start with a letter or digit and contain only letters, digits, `_`, `-`, `.` and `:`.
Pattern: 
`^[A-Za-z0-9][A-Za-z0-9._:-]*$`
Example:
`"ext_1337"`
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
description
string | null

The description of the product.
visibility
enum\<string\>
default:
public
The visibility of the product.
Available options
:
`draft`
,
`private`
,
`public`
medias
string\<uuid4\>\[\] | null
List of file IDs. Each one must be on the same organization as the product, of type `product_media` and correctly uploaded.
attached_custom_fields
AttachedCustomFieldCreate · object\[\]
List of custom fields to attach.
> **Show child attributes**
organization_id
string\<uuid4\> | null

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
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
trial_payment_setup_required
boolean
default:
true
Whether customers must provide a payment method to start a trial. If `false`, customers can start a trial without entering payment details.
recurring_interval_count
integer
default:
1
Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on.
Required range
: 
`1 <= x <= 999`
meter_interval
enum\<string\> | null
Optional meter cycle, independent of the billing interval. When set, overage settlement, meter resets and meter-credit grants run on this cadence rather than the billing interval — e.g. yearly billing with monthly credits. It must evenly divide the billing interval. If `None`, metered concerns follow the billing interval. Once set, it can't be changed.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
meter_interval_count
integer | null
Number of meter interval units. Defaults to 1 when `meter_interval` is set. Ignored when `meter_interval` is `None`.
Required range
: 
`1 <= x <= 999`
#### Response
201
application/json

Product created.
A product.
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
name
string
required
The name of the product.
description
string | null
required
The description of the product.
visibility
enum\<string\>
required
The visibility of the product.
Available options
:
`draft`
,
`private`
,
`public`
recurring_interval
enum\<string\> | null
required
The recurring interval of the product. If `None`, the product is a one-time purchase.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
recurring_interval_count
integer | null
required
Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products.
meter_interval
enum\<string\> | null
required
The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval.
Available options
:
`day`
,
`week`
,
`month`
,
`year`
meter_interval_count
integer | null
required
Number of meter interval units. None when no meter cycle is set.
is_recurring
boolean
required
Whether the product is a subscription.
is_archived
boolean
required
Whether the product is archived and no longer available.
organization_id
string\<uuid4\>
required
The ID of the organization owning the product.
trial_payment_setup_required
boolean
required
Whether customers must provide a payment method to start a trial. If `false`, customers can start a trial without entering payment details.
catalog_id
string\<uuid4\> | null
required
ID of the catalog that introduced this version of the product. None for products not managed by declarative config.
is_current
boolean
required
Whether this is the current version of the product.
external_id
string | null
required
An ID from your own system to reference this resource. It must be unique within the organization for this type of resource.
Example:
`"ext_1337"`
metadata
object
required
> **Show child attributes**
is_deletable
boolean
required

Whether the product can be permanently deleted. Products referenced by an order, subscription, trial or discount cannot be deleted.
prices
(ProductPriceFixed · object | ProductPriceCustom · object | ProductPriceSeatBased · object | ProductPriceUnitBased · object | ProductPriceMeteredUnit · object | ProductPriceMeteredTiers · object)\[\]
required
List of prices for this product.
A fixed price for a product.
> **Show child attributes**
benefits
(BenefitCustom · object | BenefitDiscord · object | BenefitGitHubRepository · object | BenefitDownloadables · object | BenefitLicenseKeys · object | BenefitMeterCredit · object | BenefitFeatureFlag · object | BenefitSlackSharedChannel · object)\[\]
required

List of benefits granted by the product.
A benefit of type `custom`.
Use it to grant any kind of benefit that doesn't fit in the other types.
> **Show child attributes**
medias
ProductMediaFileRead · object\[\]
required

List of medias associated to the product.
> **Show child attributes**
attached_custom_fields
AttachedCustomField · object\[\]
required

List of custom fields attached to the product.
> **Show child attributes**
