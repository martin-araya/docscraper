---
title: Accept Dispute - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/disputes/accept-dispute
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:57.363460Z'
content_hash: a4717e3c74a5296fa98fba0dc2419a80cc238da804e00355e1ba6f240de88dee
breadcrumbs: []
parent: null
order: 637
license: null
---

Disputes

# Accept Dispute <a id="page-title"></a>

Accept a dispute, conceding the chargeback.
Closes the dispute with the processor (settling it as `lost`) and records
the merchant’s decision on the dispute’s support case.
**Scopes**: `disputes:write`
POST
/
v1
/
disputes
/
{id}
/
accept
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.disputes.accept(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.disputes.accept(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/disputes/{id}/accept \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/disputes/{id}/accept', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/disputes/{id}/accept",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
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

	url := "https://api.polar.sh/v1/disputes/{id}/accept"

	req, _ := http.NewRequest("POST", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/disputes/{id}/accept")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/disputes/{id}/accept")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
404
409
422

```json
{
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
  "payment_id": "42b94870-36b9-4573-96b6-b90b1c99a353",
  "customer": {
    "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "metadata": {},
    "email_verified": true,
    "type": "individual",
    "name": "John Doe",
    "billing_name": "John Doe",
    "billing_address": {
      "country": "US",
      "line1": "<string>",
      "line2": "<string>",
      "postal_code": "<string>",
      "city": "<string>",
      "state": "<string>"
    },
    "tax_id": {
      "[0]": "<string>"
    },
    "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
    "deleted_at": "2026-01-01T00:00:00.000000Z",
    "first_user_event_at": "2026-01-01T00:00:00.000000Z",
    "avatar_url": "https://www.gravatar.com/avatar/xxx?d=404",
    "external_id": "usr_1337",
    "email": "customer@example.com",
    "locale": "<string>",
    "default_payment_method_id": "<string>"
  },
  "case_id": "<string>",
  "evidence_requirements": [
    {
      "field": "access_activity_log",
      "kind": "text",
      "source": "merchant"
    }
  ]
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
  "error": "DisputeNotOpenError",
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
disputes:write
pat
disputes:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The dispute ID.
#### Response
200
application/json

Successful Response
Schema representing a dispute.
A dispute is a challenge raised by a customer or their bank regarding a payment.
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
status
enum\<string\>
required
Status of the dispute. `prevented` means we issued a refund before the dispute was escalated, avoiding any fees.
Available options
:
`prevented`
,
`early_warning`
,
`needs_response`
,
`under_review`
,
`lost`
,
`won`
Examples:
`"needs_response"`
`"prevented"`
resolved
boolean
required
Whether the dispute has been resolved (won or lost).
Example:
`false`
closed
boolean
required
Whether the dispute is closed (prevented, won, or lost).
Example:
`false`
amount
integer
required
Amount in cents disputed.
Example:
`1000`
tax_amount
integer
required
Tax amount in cents disputed.
Example:
`200`
currency
string
required
Currency code of the dispute.
Example:
`"usd"`
reason
string | null
required
The reason for the dispute as reported by the card network (e.g. `fraudulent`, `product_not_received`). `None` until the processor reports it.
Example:
`"fraudulent"`
evidence_due_by
string\<date-time\> | null
required
Deadline to submit evidence in response to the dispute. `None` when no response is required.
Example:
`"2026-01-01T00:00:00.000000Z"`
past_due
boolean
required
Whether the evidence submission deadline has passed.
Example:
`false`
order_id
string\<uuid4\>
required
The ID of the order associated with the dispute.
Example:
`"57107b74-8400-4d80-a2fc-54c2b4239cb3"`
payment_id
string\<uuid4\>
required
The ID of the payment associated with the dispute.
Example:
`"42b94870-36b9-4573-96b6-b90b1c99a353"`
customer
DisputeCustomer · object
required
The customer who was charged for the disputed payment.
> **Show child attributes**
case_id
string\<uuid4\> | null
required

The ID of the support case for this dispute, if one was opened.
evidence_requirements
DisputeEvidenceRequirement · object\[\]
required
The evidence to provide when countering the dispute, based on its `reason`.
> **Show child attributes**
