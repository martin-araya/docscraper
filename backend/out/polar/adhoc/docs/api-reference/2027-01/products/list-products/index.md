---
title: List Products - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/products/list-products
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:54.432964Z'
content_hash: fb5d182baa22c722fc02e8bf79b72e0d3f01a6da6e983455d69c66021f338ca3
breadcrumbs: []
parent: null
order: 646
license: null
---

Products

# List Products <a id="page-title"></a>

List products.
**Scopes**: `products:read` `products:write`
GET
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

for item in polar.products.iter_list(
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

for await (const item of polar.products.iterList(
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
  --url https://api.polar.sh/v1/products/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/products/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/products/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/products/")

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
products:read
pat
products:write
pat
products:read
oat
products:write
oat

#### Query Parameters
id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by product ID.
The product ID.
external_id
string
string\[\]
Filter by product external ID.
organization_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
catalog_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by catalog ID.
catalog_status
enum\<string\>
enum\<string\>\[\]
Filter by catalog status.
Available options
:
`draft`
,
`live`
,
`archived`
query
string | null
Filter by product name.
is_archived
boolean | null
Filter on archived products.
is_recurring
boolean | null
Filter on recurring products. If `true`, only subscriptions tiers are returned. If `false`, only one-time purchase products are returned.
benefit_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter products granting specific benefit.
The benefit ID.
visibility
enum\<string\>\[\] | null
Filter by visibility.
Available options
:
`draft`
,
`private`
,
`public`
meter_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter products with a metered price on one of these meters.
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
`name`
,
`-name`
,
`price_amount_type`
,
`-price_amount_type`
,
`price_amount`
,
`-price_amount`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
items
Product · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
