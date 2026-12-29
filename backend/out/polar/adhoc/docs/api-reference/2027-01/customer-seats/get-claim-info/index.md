---
title: Get Claim Info - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer-seats/get-claim-info
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:20.716356Z'
content_hash: 5c0c69e064cc0f2a5cd6aca968b886885373db9de4f4fa8f97272f01aff0afe7
breadcrumbs: []
parent: null
order: 697
license: null
---

Customer Seats

# Get Claim Info <a id="page-title"></a>

Get claim information for a customer seat invitation.
GET
/
v1
/
customer-seats
/
claim
/
{invitation_token}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_seats.get_claim_info(
    'string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerSeats.getClaimInfo(
  "string",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-seats/claim/{invitation_token}
```

```javascript
const options = {method: 'GET'};

fetch('https://api.polar.sh/v1/customer-seats/claim/{invitation_token}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-seats/claim/{invitation_token}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://api.polar.sh/v1/customer-seats/claim/{invitation_token}"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-seats/claim/{invitation_token}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-seats/claim/{invitation_token}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```
200
422

```json
{
  "product_name": "<string>",
  "product_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
  "organization_name": "<string>",
  "organization_slug": "<string>",
  "customer_email": "<string>",
  "can_claim": true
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

#### Path Parameters
invitation_token
string
required

#### Response
200
application/json

Successful Response
Read-only information about a seat claim invitation.
Safe for email scanners - no side effects when fetched.
product_name
string
required
Name of the product
product_id
string\<uuid\>
required
ID of the product
organization_name
string | null
required
Name of the organization
organization_slug
string | null
required
Slug of the organization
customer_email
string
required
Email of the customer assigned to this seat
can_claim
boolean
required
Whether the seat can be claimed
