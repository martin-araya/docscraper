---
title: Update Benefit Grant - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/update-benefit-grant
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:32.688253Z'
content_hash: ed5ace9aa0ae97a55e0bd1034a54d5f30831840592d1eac330fedead146ac2a9
breadcrumbs: []
parent: null
order: 740
license: null
---

Benefit Grants

# Update Benefit Grant <a id="page-title"></a>

Update a benefit grant for the authenticated customer.
**Scopes**: `customer_portal:write`
PATCH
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

response = polar.customer_portal.benefit_grants.update(
    '00000000-0000-4000-8000-000000000000',
    benefit_type='discord',
    properties={'account_id': 'string'},
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.benefitGrants.update(
  "00000000-0000-4000-8000-000000000000",
  {
    "benefit_type": "discord",
    "properties": {
      "account_id": "string"
    }
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/customer-portal/benefit-grants/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "benefit_type": "discord",
  "properties": {
    "account_id": "<string>"
  }
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({benefit_type: 'discord', properties: {account_id: '<string>'}})
};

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
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'benefit_type' => 'discord',
    'properties' => [
        'account_id' => '<string>'
    ]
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

	url := "https://api.polar.sh/v1/customer-portal/benefit-grants/{id}"

	payload := strings.NewReader("{\n  \"benefit_type\": \"discord\",\n  \"properties\": {\n    \"account_id\": \"<string>\"\n  }\n}")

	req, _ := http.NewRequest("PATCH", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/customer-portal/benefit-grants/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"benefit_type\": \"discord\",\n  \"properties\": {\n    \"account_id\": \"<string>\"\n  }\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/benefit-grants/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"benefit_type\": \"discord\",\n  \"properties\": {\n    \"account_id\": \"<string>\"\n  }\n}"

response = http.request(request)
puts response.read_body
```
200
403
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
  "error": "NotPermitted",
  "detail": "<string>"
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
customer_portal:write
customer\_session
customer_portal:write
member\_session

#### Path Parameters
id
string\<uuid4\>
required

The benefit grant ID.
#### Body
application/json

benefit_type
string
required
Allowed value: 
`"discord"`
properties
CustomerBenefitGrantDiscordPropertiesUpdate · object
required
> **Show child attributes**

#### Response
200
application/json

Benefit grant updated.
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
