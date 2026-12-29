---
title: Export Orders - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/orders/export-orders
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:50.402212Z'
content_hash: dcb0074d0d64face2c24388af2c37deeb874be2f88b8ee4c5d9b2f844a915825
breadcrumbs: []
parent: null
order: 631
license: null
---

Orders

# Export Orders <a id="page-title"></a>

Export orders as a CSV file.
**Scopes**: `orders:read`
GET
/
v1
/
orders
/
export
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.orders.export(
    timezone='UTC',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.orders.export(
  {
    "timezone": "UTC"
  },
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/orders/export \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/orders/export', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/orders/export",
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

	url := "https://api.polar.sh/v1/orders/export"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/orders/export")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/orders/export")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
422

```text
<string>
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
orders:read
pat
orders:read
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
created_after
string\<date-time\> | null
Only include orders created after this date. Must include a UTC offset.
created_before
string\<date-time\> | null
Only include orders created before this date. Must include a UTC offset.
timezone
string
default:
UTC
Time zone used to render dates in the CSV.
columns
enum\<string\>
enum\<string\>\[\]
Columns to include in the CSV, in order. Defaults to email, created\_at, product, net\_amount, currency, status and invoice\_number.
Available options
:
`email`
,
`created_at`
,
`product`
,
`net_amount`
,
`currency`
,
`status`
,
`invoice_number`
,
`customer_name`
,
`billing_name`
,
`billing_country`
,
`subtotal_amount`
,
`discount_amount`
,
`tax_amount`
,
`total_amount`
,
`refunded_amount`
,
`billing_reason`
#### Response
200
text/csv

Successful Response
The response is of type `string`.
