---
title: Delete Customer by External ID - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/customers/delete-customer-by-external-id
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:54.277464Z'
content_hash: 2e535418b1dbc2ce76ebb9628cedfc63ebc8621fb4dd7524b73b74dc13406a98
breadcrumbs: []
parent: null
order: 398
license: null
---

Customers

# Delete Customer by External ID <a id="page-title"></a>

Delete a customer by external ID.
Immediately cancels any active subscriptions and revokes any active benefits.
Set `anonymize=true` to also anonymize PII for GDPR compliance.
**Scopes**: `customers:write`
DELETE
/
v1
/
customers
/
external
/
{external_id}
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

polar.customers.delete_external(
    'string',
    anonymize=False,
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.customers.deleteExternal(
  "string",
  {
    "anonymize": false
  },
);
```

```bash
curl --request DELETE \
  --url https://api.polar.sh/v1/customers/external/{external_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'DELETE', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customers/external/{external_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/external/{external_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "DELETE",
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

	url := "https://api.polar.sh/v1/customers/external/{external_id}"

	req, _ := http.NewRequest("DELETE", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.delete("https://api.polar.sh/v1/customers/external/{external_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/external/{external_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Delete.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
404
422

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
customers:write
pat
customers:write
oat

#### Path Parameters
external_id
string
required

The customer external ID.
#### Query Parameters
anonymize
boolean
default:
false

If true, also anonymize the customer's personal data for GDPR compliance.
#### Response
204

Customer deleted.
