---
title: Create Customer Session - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer-sessions/create-customer-session
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:29.855817Z'
content_hash: f03348e0d8a3d1ed9fcb09e7cc17c5e59f47b439bc1d2fff5ad9e41aeb46c704
breadcrumbs: []
parent: null
order: 723
license: null
---

Sessions

# Create Customer Session <a id="page-title"></a>

Create a customer session.
For organizations with `member_model_enabled`, this will automatically
create a member session for the owner member of the customer.
**Scopes**: `customer_sessions:write`
POST
/
v1
/
customer-sessions
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_sessions.create(
    return_url='https://example.com/account',
    customer_id='00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerSessions.create(
  {
    "return_url": "https://example.com/account",
    "customer_id": "00000000-0000-4000-8000-000000000000"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customer-sessions/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "customer_id": "<string>",
  "member_id": "<string>",
  "external_member_id": "<string>",
  "return_url": "https://example.com/account"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    customer_id: '<string>',
    member_id: '<string>',
    external_member_id: '<string>',
    return_url: 'https://example.com/account'
  })
};

fetch('https://api.polar.sh/v1/customer-sessions/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-sessions/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'customer_id' => '<string>',
    'member_id' => '<string>',
    'external_member_id' => '<string>',
    'return_url' => 'https://example.com/account'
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

	url := "https://api.polar.sh/v1/customer-sessions/"

	payload := strings.NewReader("{\n  \"customer_id\": \"<string>\",\n  \"member_id\": \"<string>\",\n  \"external_member_id\": \"<string>\",\n  \"return_url\": \"https://example.com/account\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customer-sessions/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"customer_id\": \"<string>\",\n  \"member_id\": \"<string>\",\n  \"external_member_id\": \"<string>\",\n  \"return_url\": \"https://example.com/account\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-sessions/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"customer_id\": \"<string>\",\n  \"member_id\": \"<string>\",\n  \"external_member_id\": \"<string>\",\n  \"return_url\": \"https://example.com/account\"\n}"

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
  "token": "<string>",
  "expires_at": "2026-01-01T00:00:00.000000Z",
  "return_url": "<string>",
  "customer_portal_url": "<string>",
  "customer_id": "<string>",
  "customer": {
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
}
```

```json
{
  "error": "HostedPortalUnavailable",
  "detail": "<string>"
}
```

```json
{
  "error": "AmbiguousExternalCustomerID",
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
customer_sessions:write
pat
customer_sessions:write
oat

#### Body
application/json

Schema for creating a customer session using a customer ID.
customer_id
string\<uuid4\>
required
ID of the customer to create a session for.
member_id
string\<uuid4\> | null
ID of the member to create a session for. When not provided and the organization has `member_model_enabled`, the owner member of the customer will be used for individual customers.
external_member_id
string | null
External ID of the member to create a session for. Alternative to `member_id`.
return_url
string\<uri\> | null
When set, a back button will be shown in the customer portal to return to this URL.
Required string length
: 
`1 - 2083`
Example:
`"https://example.com/account"`
#### Response
201
application/json

Customer session created.
A customer session that can be used to authenticate as a customer.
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
token
string
required
expires_at
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
return_url
string | null
required
customer_portal_url
string
required
customer_id
string\<uuid4\>
required
customer
CustomerIndividual · object
required
A customer in an organization.
> **Show child attributes**
