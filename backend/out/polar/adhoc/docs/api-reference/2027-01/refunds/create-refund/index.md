---
title: Create Refund - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/refunds/create-refund
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:21.465625Z'
content_hash: c19f3368e003be71e14942a524655b5cc11bfa21619746c9cf635feaf0af0d2e
breadcrumbs: []
parent: null
order: 643
license: null
---

Refunds

# Create Refund <a id="page-title"></a>

Create a refund.
**Scopes**: `refunds:write`
POST
/
v1
/
refunds
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.refunds.create(
    order_id='00000000-0000-4000-8000-000000000000',
    reason='duplicate',
    amount=1,
    revoke_benefits=False,
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.refunds.create(
  {
    "order_id": "00000000-0000-4000-8000-000000000000",
    "reason": "duplicate",
    "amount": 1,
    "revoke_benefits": false
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/refunds/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "order_id": "<string>",
  "amount": 123,
  "metadata": {},
  "comment": "<string>",
  "revoke_benefits": false
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    order_id: '<string>',
    amount: 123,
    metadata: {},
    comment: '<string>',
    revoke_benefits: false
  })
};

fetch('https://api.polar.sh/v1/refunds/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/refunds/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'order_id' => '<string>',
    'amount' => 123,
    'metadata' => [

    ],
    'comment' => '<string>',
    'revoke_benefits' => false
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

	url := "https://api.polar.sh/v1/refunds/"

	payload := strings.NewReader("{\n  \"order_id\": \"<string>\",\n  \"amount\": 123,\n  \"metadata\": {},\n  \"comment\": \"<string>\",\n  \"revoke_benefits\": false\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/refunds/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"order_id\": \"<string>\",\n  \"amount\": 123,\n  \"metadata\": {},\n  \"comment\": \"<string>\",\n  \"revoke_benefits\": false\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/refunds/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"order_id\": \"<string>\",\n  \"amount\": 123,\n  \"metadata\": {},\n  \"comment\": \"<string>\",\n  \"revoke_benefits\": false\n}"

response = http.request(request)
puts response.read_body
```
201
403
409
422

```json
{
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "metadata": {},
  "status": "pending",
  "reason": "duplicate",
  "amount": 123,
  "tax_amount": 123,
  "currency": "<string>",
  "organization_id": "<string>",
  "order_id": "<string>",
  "subscription_id": "<string>",
  "customer_id": "<string>",
  "revoke_benefits": true,
  "dispute": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "<string>",
    "status": "needs_response",
    "resolved": false,
    "closed": false,
    "amount": 1000,
    "tax_amount": 200,
    "currency": "usd",
    "reason": "fraudulent",
    "evidence_due_by": "2026-01-01T00:00:00.000000Z",
    "past_due": false,
    "order_id": "57107b74-8400-4d80-a2fc-54c2b4239cb3",
    "payment_id": "42b94870-36b9-4573-96b6-b90b1c99a353"
  }
}
```

```json
{
  "error": "RefundedAlready",
  "detail": "<string>"
}
```

```json
{
  "error": "RefundPaymentAlreadyRefundedByStripe",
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
refunds:write
pat
refunds:write
oat

#### Body
application/json
order_id
string\<uuid4\>
required
reason
enum\<string\>
required

Reason for the refund.
Available options
:
`duplicate`
,
`fraudulent`
,
`customer_request`
,
`service_disruption`
,
`satisfaction_guarantee`
,
`other`
amount
integer
required
Amount to refund in cents. Minimum is 1.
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
comment
string | null

An internal comment about the refund.
revoke_benefits
boolean
default:
false
Should this refund trigger the associated customer benefits to be revoked?
Note:
Only allowed in case the `order` is a one-time purchase.
Subscriptions automatically revoke customer benefits once the
subscription itself is revoked, i.e fully canceled.
#### Response
201
application/json

Refund created.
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
string\<uuid4\>
required
The ID of the object.
metadata
object
required
> **Show child attributes**
status
enum\<string\>
required
Available options
:
`pending`
,
`succeeded`
,
`failed`
,
`canceled`
reason
enum\<string\>
required
Available options
:
`duplicate`
,
`fraudulent`
,
`customer_request`
,
`service_disruption`
,
`satisfaction_guarantee`
,
`dispute_prevention`
,
`tax_refund`
,
`vat_reverse_charge_correction`
,
`other`
amount
integer
required
tax_amount
integer
required
currency
string
required
organization_id
string\<uuid4\>
required
order_id
string\<uuid4\>
required
subscription_id
string\<uuid4\> | null
required
customer_id
string\<uuid4\>
required
revoke_benefits
boolean
required
dispute
RefundDispute · object | null
required

Dispute associated with a refund,
in case we prevented a dispute by issuing a refund.
> **Show child attributes**
