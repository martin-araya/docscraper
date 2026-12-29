---
title: List Seats - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer-seats/list-seats
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:05.190862Z'
content_hash: 02888b2bef697fcc45ebe1e9dac45a6f160f16786df9c91edecb37eeb84e3701
breadcrumbs: []
parent: null
order: 694
license: null
---

Customer Seats

# List Seats <a id="page-title"></a>

List seats for a subscription or order.
**Scopes**: `customer_seats:read`
GET
/
v1
/
customer-seats
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_seats.list_seats()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerSeats.listSeats();
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-seats \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-seats', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-seats",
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

	url := "https://api.polar.sh/v1/customer-seats"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-seats")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-seats")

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
  "seats": [
    {
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
      "subscription_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
      "order_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
      "status": "pending",
      "customer_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
      "member_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
      "member": {
        "id": "<string>",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "customer_id": "<string>",
        "email": "member@example.com",
        "name": "Jane Doe",
        "external_id": "usr_1337",
        "role": "owner"
      },
      "email": "<string>",
      "customer_email": "<string>",
      "invitation_token_expires_at": "2026-01-01T00:00:00.000000Z",
      "claimed_at": "2026-01-01T00:00:00.000000Z",
      "revoked_at": "2026-01-01T00:00:00.000000Z",
      "seat_metadata": {}
    }
  ],
  "available_seats": 123,
  "total_seats": 123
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
customer_seats:read
pat
customer_seats:read
oat

#### Query Parameters
subscription_id
string\<uuid4\> | null
order_id
string\<uuid4\> | null

#### Response
200
application/json

Successful Response
seats
CustomerSeat · object\[\]
required
List of seats
> **Show child attributes**
available_seats
integer
required

Number of available seats
total_seats
integer
required
Total number of seats for the subscription
