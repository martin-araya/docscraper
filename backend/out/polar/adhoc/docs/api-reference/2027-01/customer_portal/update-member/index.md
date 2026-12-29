---
title: Update Member - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/update-member
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:46.055632Z'
content_hash: 4bcecc063f0d75118358d5c32aba3320fce195ec193ebe1eac3f4871682bdcf1
breadcrumbs: []
parent: null
order: 757
license: null
---

Members

# Update Member <a id="page-title"></a>

Update a member’s name or role.
Only available to owners and billing managers of team customers.
Rules:
- Cannot modify your own role (to prevent self-demotion)
- Customer must have exactly one owner at all times
PATCH
/
v1
/
customer-portal
/
members
/
{id}
Try it
Python

Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.members.update_member(
    '00000000-0000-4000-8000-000000000000',
    name='Jane Doe',
    role='billing_manager',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.members.updateMember(
  "00000000-0000-4000-8000-000000000000",
  {
    "name": "Jane Doe",
    "role": "billing_manager"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/customer-portal/members/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "Jane Doe",
  "role": "billing_manager"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({name: 'Jane Doe', role: 'billing_manager'})
};

fetch('https://api.polar.sh/v1/customer-portal/members/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/members/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => 'Jane Doe',
    'role' => 'billing_manager'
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

	url := "https://api.polar.sh/v1/customer-portal/members/{id}"

	payload := strings.NewReader("{\n  \"name\": \"Jane Doe\",\n  \"role\": \"billing_manager\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/customer-portal/members/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"Jane Doe\",\n  \"role\": \"billing_manager\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/members/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"Jane Doe\",\n  \"role\": \"billing_manager\"\n}"

response = http.request(request)
puts response.read_body
```
200
422

```json
{
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "email": "<string>",
  "name": "<string>",
  "role": "owner"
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
Authorization
string
header
required

Member session tokens are specific tokens that are used to authenticate members on your organization. You can create those sessions programmatically using the [Create Member Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:write

#### Path Parameters
id
string\<uuid\>
required

#### Body
application/json

Schema for updating a member in the customer portal.
name
string
The new name for the member.
Maximum string length
: 
`256`
Example:
`"Jane Doe"`
role
enum\<string\>
The new role for the member.
Available options
:
`owner`
,
`billing_manager`
,
`member`
Examples:
`"billing_manager"`
`"member"`
#### Response
200
application/json

Member updated.
A member of the customer's team as seen in the customer portal.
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
email
string
required
The email address of the member.
name
string | null
required
The name of the member.
role
enum\<string\>
required
The role of the member within the team.
Available options
:
`owner`
,
`billing_manager`
,
`member`
