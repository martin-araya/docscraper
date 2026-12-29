---
title: Get Benefit Grant - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/get-benefit-grant
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:43.656387Z'
content_hash: 2f8a174de5ef9701dc34288d6afadee49ef5c461f99b28e25c40144b40d837e2
breadcrumbs: []
parent: null
order: 739
license: null
---

Benefit Grants

# Get Benefit Grant <a id="page-title"></a>

Get a benefit grant by ID for the authenticated customer.
**Scopes**: `customer_portal:read` `customer_portal:write`
GET
/
v1
/
customer-portal
/
benefit-grants
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.benefit_grants.get(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.benefitGrants.get(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-portal/benefit-grants/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/benefit-grants/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/benefit-grants/{id}",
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

	url := "https://api.polar.sh/v1/customer-portal/benefit-grants/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/benefit-grants/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/benefit-grants/{id}")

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
  "manually_granted_at": "2026-01-01T00:00:00.000000Z",
  "manually_revoked_at": "2026-01-01T00:00:00.000000Z",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "granted_at": "2026-01-01T00:00:00.000000Z",
  "revoked_at": "2026-01-01T00:00:00.000000Z",
  "customer_id": "<string>",
  "benefit_id": "<string>",
  "subscription_id": "<string>",
  "order_id": "<string>",
  "is_granted": true,
  "is_revoked": true,
  "customer": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "<string>",
    "email": "<string>",
    "email_verified": true,
    "name": "<string>",
    "billing_name": "<string>",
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
    "oauth_accounts": {},
    "default_payment_method_id": "<string>",
    "type": "individual",
    "locale": "<string>"
  },
  "benefit": {
    "id": "<string>",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "type": "discord",
    "description": "<string>",
    "selectable": true,
    "deletable": true,
    "is_deleted": true,
    "organization_id": "<string>",
    "organization": {
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "display_name": "<string>",
      "name": "<string>",
      "slug": "<string>",
      "avatar_url": "<string>",
      "proration_behavior": "invoice",
      "allow_customer_updates": true
    },
    "properties": {
      "guild_id": "<string>"
    }
  },
  "properties": {
    "account_id": "<string>",
    "guild_id": "<string>",
    "role_id": "<string>",
    "granted_account_id": "<string>"
  },
  "member_id": "<string>",
  "error": {
    "message": "<string>",
    "type": "<string>",
    "timestamp": "<string>"
  },
  "member": {
    "id": "<string>",
    "oauth_accounts": {}
  }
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

The benefit grant ID.
#### Response
200
application/json

Successful Response
manually_granted_at
string\<date-time\> | null
required
When the manual grant was requested, if applicable.
Example:
`"2026-01-01T00:00:00.000000Z"`
manually_revoked_at
string\<date-time\> | null
required
When this grant was manually revoked, if applicable.
Example:
`"2026-01-01T00:00:00.000000Z"`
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
granted_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
revoked_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
customer_id
string\<uuid4\>
required
benefit_id
string\<uuid4\>
required
subscription_id
string\<uuid4\> | null
required
order_id
string\<uuid4\> | null
required
is_granted
boolean
required
is_revoked
boolean
required
customer
CustomerPortalCustomer · object
required
> **Show child attributes**
benefit
BenefitDiscordSubscriber · object
required

> **Show child attributes**
properties
BenefitGrantDiscordProperties · object
required

> **Show child attributes**
member_id
string\<uuid4\> | null
error
BenefitGrantError · object | null

> **Show child attributes**
member
CustomerBenefitGrantMember · object | null

> **Show child attributes**
