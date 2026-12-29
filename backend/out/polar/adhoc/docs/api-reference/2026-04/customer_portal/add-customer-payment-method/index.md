---
title: Add Customer Payment Method - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customer_portal/add-customer-payment-method
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:34.957506Z'
content_hash: 2f336228d3e28977cc09c905c4ee133a83593ea97975a847465bb93ad77a655b
breadcrumbs: []
parent: null
order: 304
license: null
---

Payment Methods

# Add Customer Payment Method <a id="page-title"></a>

Add a payment method to the authenticated customer.
POST
/
v1
/
customer-portal
/
customers
/
me
/
payment-methods
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.customers.add_payment_method(
    confirmation_token_id='string',
    set_default=True,
    return_url='string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.customers.addPaymentMethod(
  {
    "confirmation_token_id": "string",
    "set_default": true,
    "return_url": "string"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customer-portal/customers/me/payment-methods \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "confirmation_token_id": "<string>",
  "set_default": true,
  "return_url": "<string>"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({confirmation_token_id: '<string>', set_default: true, return_url: '<string>'})
};

fetch('https://api.polar.sh/v1/customer-portal/customers/me/payment-methods', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/customers/me/payment-methods",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'confirmation_token_id' => '<string>',
    'set_default' => true,
    'return_url' => '<string>'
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

	url := "https://api.polar.sh/v1/customer-portal/customers/me/payment-methods"

	payload := strings.NewReader("{\n  \"confirmation_token_id\": \"<string>\",\n  \"set_default\": true,\n  \"return_url\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customer-portal/customers/me/payment-methods")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"confirmation_token_id\": \"<string>\",\n  \"set_default\": true,\n  \"return_url\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/customers/me/payment-methods")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"confirmation_token_id\": \"<string>\",\n  \"set_default\": true,\n  \"return_url\": \"<string>\"\n}"

response = http.request(request)
puts response.read_body
```
201
400
422

```json
{
  "status": "succeeded",
  "payment_method": {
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
    }
  }
}
```

```json
{
  "error": "PaymentMethodSetupFailed",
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

#### Body
application/json
confirmation_token_id
string
required
set_default
boolean
required
return_url
string
required

#### Response
201
application/json

Payment method created or setup initiated.
status
string
required
Allowed value: 
`"succeeded"`
payment_method
PaymentMethodCard · object
required
> **Show child attributes**
