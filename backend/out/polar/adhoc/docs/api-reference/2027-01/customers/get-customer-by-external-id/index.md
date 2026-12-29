---
title: Get Customer by External ID - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customers/get-customer-by-external-id
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:31.793541Z'
content_hash: 9a917b5b019132dda1dcc6cc6d9ca60764b74bb7d04f924f9791b90c6782d647
breadcrumbs: []
parent: null
order: 614
license: null
---

Customers

# Get Customer by External ID <a id="page-title"></a>

Get a customer by external ID.
**Scopes**: `customers:read` `customers:write`
GET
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
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customers.get_external(
    'string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customers.getExternal(
  "string",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customers/external/{external_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/customers/external/{external_id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customers/external/{external_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/external/{external_id}")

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
  "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "metadata": {},
  "email": "customer@example.com",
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
  "locale": "<string>",
  "default_payment_method_id": "<string>"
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
external_id
string
required

The customer external ID.
#### Response
200
application/json

Successful Response
A customer in an organization.
id
string\<uuid4\>
required
The ID of the customer.
Example:
`"992fae2a-2a17-4b7a-8d9e-e287cf90131b"`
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
metadata
object
required
> **Show child attributes**
email
string
required

The email address of the customer. This must be unique within the organization.
Example:
`"customer@example.com"`
email_verified
boolean
required
Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address.
Example:
`true`
type
string
required
The type of customer.
Allowed value: 
`"individual"`
Example:
`"individual"`
name
string | null
required
The name of the customer.
Example:
`"John Doe"`
billing_name
string | null
required
The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set.
Example:
`"John Doe"`
billing_address
Address · object | null
required
> **Show child attributes**
tax_id
Tax Id · object | null
required

> **Show child attributes**
organization_id
string\<uuid4\>
required

The ID of the organization owning the customer.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
deleted_at
string\<date-time\> | null
required
Timestamp for when the customer was soft deleted.
Example:
`"2026-01-01T00:00:00.000000Z"`
first_user_event_at
string\<date-time\> | null
required
Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested.
Example:
`"2026-01-01T00:00:00.000000Z"`
avatar_url
string | null
required
Example:
`"https://www.gravatar.com/avatar/xxx?d=404"`
external_id
string | null
The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated.
Example:
`"usr_1337"`
locale
string | null
default_payment_method_id
string\<uuid4\> | null
The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details.
