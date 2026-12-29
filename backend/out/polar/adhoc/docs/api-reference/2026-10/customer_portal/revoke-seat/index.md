---
title: Revoke Seat - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/customer_portal/revoke-seat
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:13.052109Z'
content_hash: 37567debc5c0ff98d6f4b4028996e7f247b67ad8a2eaea4a28429b9575ff2d01
breadcrumbs: []
parent: null
order: 519
license: null
---

Seats

# Revoke Seat <a id="page-title"></a>
DELETE
/
v1
/
customer-portal
/
seats
/
{seat_id}
Try it
Python

Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.seats.revoke_seat(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.seats.revokeSeat(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request DELETE \
  --url https://api.polar.sh/v1/customer-portal/seats/{seat_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'DELETE', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/seats/{seat_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/seats/{seat_id}",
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

	url := "https://api.polar.sh/v1/customer-portal/seats/{seat_id}"

	req, _ := http.NewRequest("DELETE", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.delete("https://api.polar.sh/v1/customer-portal/seats/{seat_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/seats/{seat_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Delete.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
422

```json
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
customer\_session
member\_session
Authorization
string
header
required

Customer session tokens are specific tokens that are used to authenticate customers on your organization. You can create those sessions programmatically using the [Create Customer Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:write
customer\_session
customer_portal:write
member\_session

#### Path Parameters
seat_id
string\<uuid4\>
required

#### Response
200
application/json

Successful Response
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
id
string\<uuid\>
required
The seat ID
subscription_id
string\<uuid\> | null
required
The subscription ID (for recurring seats)
order_id
string\<uuid\> | null
required
The order ID (for one-time purchase seats)
status
enum\<string\>
required
Status of the seat
Available options
:
`pending`
,
`claimed`
,
`revoked`
customer_id
string\<uuid\> | null
required
The customer ID. When member\_model\_enabled is true, this is the billing customer (purchaser). When false, this is the seat member customer.
member_id
string\<uuid\> | null
required
The member ID of the seat occupant
member
Member · object | null
required
The member associated with this seat
> **Show child attributes**
email
string | null
required

Email of the seat member (set when member\_model\_enabled is true)
customer_email
string | null
required
The assigned customer email
invitation_token_expires_at
string\<date-time\> | null
required
When the invitation token expires
Example:
`"2026-01-01T00:00:00.000000Z"`
claimed_at
string\<date-time\> | null
required
When the seat was claimed
Example:
`"2026-01-01T00:00:00.000000Z"`
revoked_at
string\<date-time\> | null
required
When the seat was revoked
Example:
`"2026-01-01T00:00:00.000000Z"`
seat_metadata
Seat Metadata · object | null
required
Additional metadata for the seat
