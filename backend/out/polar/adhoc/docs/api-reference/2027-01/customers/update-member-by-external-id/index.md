---
title: Update Member by External ID - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customers/update-member-by-external-id
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:48.620341Z'
content_hash: 86a5bccec199c8c88467603197caee5f6ac2a4ea3d2bbd54690a662a7f9cfe49
breadcrumbs: []
parent: null
order: 691
license: null
---

Members

# Update Member by External ID <a id="page-title"></a>

Update a member by external ID for a customer identified by its external ID.
**Scopes**: `members:write`
PATCH
/
v1
/
customers
/
external
/
{external_id}
/
members
/
{member_external_id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customers.members.update_external(
    'string',
    'string',
    name='Jane Doe',
    role='member',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customers.members.updateExternal(
  "string",
  "string",
  {
    "name": "Jane Doe",
    "role": "member"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "Jane Doe",
  "email": "jsmith@example.com",
  "role": "member"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({name: 'Jane Doe', email: 'jsmith@example.com', role: 'member'})
};

fetch('https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => 'Jane Doe',
    'email' => 'jsmith@example.com',
    'role' => 'member'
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

	url := "https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}"

	payload := strings.NewReader("{\n  \"name\": \"Jane Doe\",\n  \"email\": \"jsmith@example.com\",\n  \"role\": \"member\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"Jane Doe\",\n  \"email\": \"jsmith@example.com\",\n  \"role\": \"member\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"Jane Doe\",\n  \"email\": \"jsmith@example.com\",\n  \"role\": \"member\"\n}"

response = http.request(request)
puts response.read_body
```
200
404
409
422

```json
{
  "id": "<string>",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "customer_id": "<string>",
  "email": "member@example.com",
  "name": "Jane Doe",
  "external_id": "usr_1337",
  "role": "owner"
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
members:write
pat
members:write
oat

#### Path Parameters
external_id
string
required

The customer external ID.
member_external_id
string
required
The member external ID.
#### Body
application/json

Schema for updating a member.
name
string
The name of the member.
Maximum string length
: 
`256`
Example:
`"Jane Doe"`
email
string\<email\>
role
enum\<string\>
The role of the member within the customer.
Available options
:
`owner`
,
`billing_manager`
,
`member`
Example:
`"member"`
#### Response
200
application/json

Member updated.
A member of a customer.
id
string\<uuid4\>
required
The ID of the member.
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
customer_id
string\<uuid4\>
required
The ID of the customer this member belongs to.
email
string
required
The email address of the member.
Example:
`"member@example.com"`
name
string | null
required
The name of the member.
Example:
`"Jane Doe"`
external_id
string | null
required
The ID of the member in your system. This must be unique within the customer.
Example:
`"usr_1337"`
role
enum\<string\>
required
The role of the member within the customer.
Available options
:
`owner`
,
`billing_manager`
,
`member`
Example:
`"owner"`
