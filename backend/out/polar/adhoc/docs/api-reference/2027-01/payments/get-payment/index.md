---
title: Get Payment - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/payments/get-payment
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:57.227907Z'
content_hash: 5e1e710a0da43fe5158f0c421a87cfb37e447e4c68aef8ea1ba9969613e4f43f
breadcrumbs: []
parent: null
order: 634
license: null
---

Payments

# Get Payment <a id="page-title"></a>

Get a payment by ID.
**Scopes**: `payments:read`
GET
/
v1
/
payments
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.payments.get(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.payments.get(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/payments/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/payments/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/payments/{id}",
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

	url := "https://api.polar.sh/v1/payments/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/payments/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/payments/{id}")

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
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "processor": "stripe",
  "status": "succeeded",
  "amount": 1000,
  "currency": "usd",
  "method": "card",
  "trigger": "subscription_cycle",
  "decline_reason": "insufficient_funds",
  "decline_message": "Your card has insufficient funds.",
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "checkout_id": "e4b478fa-cd25-4253-9f1f-8a41e6370ede",
  "order_id": "e4b478fa-cd25-4253-9f1f-8a41e6370ede",
  "method_metadata": {
    "brand": "visa",
    "last4": "4242",
    "wallet": "apple_pay"
  },
  "processor_metadata": {}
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
payments:read
pat
payments:read
oat

#### Path Parameters
id
string\<uuid4\>
required

The payment ID.
#### Response
200
application/json

Successful Response
Schema of a payment with a card payment method.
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
processor
enum\<string\>
required
The payment processor.
Available options
:
`stripe`
Example:
`"stripe"`
status
enum\<string\>
required
The payment status.
Available options
:
`pending`
,
`succeeded`
,
`failed`
Example:
`"succeeded"`
amount
integer
required
The payment amount in cents.
Example:
`1000`
currency
string
required
The payment currency
Example:
`"usd"`
method
string
required
The payment method used.
Allowed value: 
`"card"`
Example:
`"card"`
trigger
enum\<string\> | null
required
What initiated this payment attempt, e.g. initial purchase, subscription renewal, or an automated dunning retry.
Available options
:
`purchase`
,
`subscription_cycle`
,
`retry_dunning`
,
`retry_customer`
,
`retry_payment_method_update`
,
`retry_admin`
,
`retry_payment_alert`
Example:
`"subscription_cycle"`
decline_reason
string | null
required
Error code, if the payment was declined.
Example:
`"insufficient_funds"`
decline_message
string | null
required
Human-readable error message, if the payment was declined.
Example:
`"Your card has insufficient funds."`
organization_id
string\<uuid4\>
required
The ID of the organization that owns the payment.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
checkout_id
string\<uuid4\> | null
required
The ID of the checkout session associated with this payment.
Example:
`"e4b478fa-cd25-4253-9f1f-8a41e6370ede"`
order_id
string\<uuid4\> | null
required
The ID of the order associated with this payment.
Example:
`"e4b478fa-cd25-4253-9f1f-8a41e6370ede"`
method_metadata
CardPaymentMetadata · object
required
Additional metadata for the card payment method.
> **Show child attributes**
processor_metadata
Processor Metadata · object

Additional metadata from the payment processor for internal use.
