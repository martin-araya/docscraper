---
title: List Checkout Links - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/checkout-links/list-checkout-links
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:43.214798Z'
content_hash: 91891e45ee821338b4bc708c1559d8e9c56ba56dd77a3e332c9a6b999598aa70
breadcrumbs: []
parent: null
order: 381
license: null
---

Checkout Links

# List Checkout Links <a id="page-title"></a>

List checkout links.
**Scopes**: `checkout_links:read` `checkout_links:write`
GET
/
v1
/
checkout-links
/
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.checkout_links.iter_list(
    page=1,
    limit=10,
    sorting=['created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.checkoutLinks.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "created_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/checkout-links/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/checkout-links/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/checkout-links/",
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

	url := "https://api.polar.sh/v1/checkout-links/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/checkout-links/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/checkout-links/")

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
      "trial_interval": "day",
      "trial_interval_count": 123,
      "metadata": {},
      "payment_processor": "stripe",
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
              "type": "recurring",
              "recurring_interval": "day",
              "price_amount": 123,
              "legacy": true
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
        "amount": 1000,
        "currency": "usd",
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
checkout_links:read
pat
checkout_links:write
pat
checkout_links:read
oat
checkout_links:write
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
`label`
,
`-label`
,
`success_url`
,
`-success_url`
,
`allow_discount_codes`
,
`-allow_discount_codes`
#### Response
200
application/json

Successful Response
items
CheckoutLink · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
