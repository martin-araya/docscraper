---
title: List Customer Payment Methods - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customers/list-customer-payment-methods
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:14.113356Z'
content_hash: 942fa25d314dcc4e6a1ea317e4aba1a096f477b2c13a819bd3dace84749cef7f
breadcrumbs: []
parent: null
order: 617
license: null
---

Customers

# List Customer Payment Methods <a id="page-title"></a>

Get saved payment methods of a customer.
**Scopes**: `customers:read` `customers:write`
GET
/
v1
/
customers
/
{id}
/
payment-methods
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.customers.iter_list_payment_methods(
    '00000000-0000-4000-8000-000000000000',
    page=1,
    limit=10,
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.customers.iterListPaymentMethods(
  "00000000-0000-4000-8000-000000000000",
  {
    "page": 1,
    "limit": 10
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customers/{id}/payment-methods \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customers/{id}/payment-methods', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/{id}/payment-methods",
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

	url := "https://api.polar.sh/v1/customers/{id}/payment-methods"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customers/{id}/payment-methods")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/{id}/payment-methods")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "items": [
    {
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "processor": "stripe",
      "customer_id": "<string>",
      "type": "card",
      "method_metadata": {
        "brand": "<string>",
        "last4": "<string>",
        "exp_month": 123,
        "exp_year": 123,
        "wallet": "<string>"
      },
      "is_default": true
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
customers:read
pat
customers:write
pat
customers:read
oat
customers:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The customer ID.
#### Query Parameters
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
#### Response
200
application/json

Successful Response
items
(CustomerPaymentMethodCard · object | CustomerPaymentMethodKrCard · object | CustomerPaymentMethodGeneric · object)\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
