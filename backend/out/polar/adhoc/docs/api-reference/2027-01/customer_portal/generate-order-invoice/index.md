---
title: Generate Order Invoice - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/generate-order-invoice
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:11.399019Z'
content_hash: 511dd017f7a3459522f57d6f7c2006666905542adafc0350a86587f1bfd24c54
breadcrumbs: []
parent: null
order: 735
license: null
---

Orders

# Generate Order Invoice <a id="page-title"></a>

Trigger generation of an order’s invoice.
POST
/
v1
/
customer-portal
/
orders
/
{id}
/
invoice
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.orders.generate_invoice(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.orders.generateInvoice(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customer-portal/orders/{id}/invoice \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/orders/{id}/invoice', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/orders/{id}/invoice",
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

	url := "https://api.polar.sh/v1/customer-portal/orders/{id}/invoice"

	req, _ := http.NewRequest("POST", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customer-portal/orders/{id}/invoice")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/orders/{id}/invoice")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
404
409
422

```json
{
  "error": "ResourceNotFound",
  "detail": "<string>"
}
```

```json
{
  "error": "OrderNotEligibleForInvoice",
  "detail": "<string>"
}
```

```json
{
  "error": "MissingInvoiceBillingDetails",
  "detail": "<string>"
}
```

> [!NOTE]
> Once the invoice is generated, it’s permanent and cannot be modified.
> Make sure the billing details (name and address) are correct before generating the invoice. You can update them before generating the invoice by calling the [`PATCH /v1/customer-portal/orders/{id}`](/docs/api-reference/customer_portal/update-order) endpoint.

> [!NOTE]
> After successfully calling this endpoint, you get a `202` response, meaning the generation of the invoice has been scheduled. It usually only takes a few seconds before you can retrieve the invoice using the [`GET /v1/customer-portal/orders/{id}/invoice`](/docs/api-reference/customer_portal/get-order-invoice) endpoint.
> If you want a reliable notification when the invoice is ready, you can listen to the [`order.updated`](/docs/api-reference/orderupdated) webhook and check the [`is_invoice_generated` field](/docs/api-reference/orderupdated#schema-data-is-invoice-generated).

#### Authorizations
customer\_session
member\_session
Authorization
string
header
required

Customer session tokens are specific tokens that are used to authenticate customers on your organization. You can create those sessions programmatically using the [Create Customer Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:read
customer\_session
customer_portal:write
customer\_session
customer_portal:read
member\_session
customer_portal:write
member\_session

#### Path Parameters
id
string\<uuid4\>
required

The order ID.
#### Response
202
application/json

Successful Response
