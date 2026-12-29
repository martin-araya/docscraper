---
title: Create Member by Customer External ID - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customers/create-member-by-customer-external-id
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:48.794298Z'
content_hash: 92ee1521183e0071042d358cb319feba753b317c4f48c372beb44576eb8a2163
breadcrumbs: []
parent: null
order: 241
license: null
---

Members

# Create Member by Customer External ID <a id="page-title"></a>

Create a new member for a customer identified by its external ID.
**Scopes**: `members:write`
POST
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
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customers.members.create_external(
    'string',
    email='member@example.com',
    external_id='usr_1337',
    role='member',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customers.members.createExternal(
  "string",
  {
    "email": "member@example.com",
    "external_id": "usr_1337",
    "role": "member"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customers/external/{external_id}/members \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "email": "member@example.com",
  "name": "Jane Doe",
  "external_id": "usr_1337",
  "role": "member"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    email: 'member@example.com',
    name: 'Jane Doe',
    external_id: 'usr_1337',
    role: 'member'
  })
};

fetch('https://api.polar.sh/v1/customers/external/{external_id}/members', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/external/{external_id}/members",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'email' => 'member@example.com',
    'name' => 'Jane Doe',
    'external_id' => 'usr_1337',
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

	url := "https://api.polar.sh/v1/customers/external/{external_id}/members"

	payload := strings.NewReader("{\n  \"email\": \"member@example.com\",\n  \"name\": \"Jane Doe\",\n  \"external_id\": \"usr_1337\",\n  \"role\": \"member\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customers/external/{external_id}/members")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"email\": \"member@example.com\",\n  \"name\": \"Jane Doe\",\n  \"external_id\": \"usr_1337\",\n  \"role\": \"member\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/external/{external_id}/members")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"email\": \"member@example.com\",\n  \"name\": \"Jane Doe\",\n  \"external_id\": \"usr_1337\",\n  \"role\": \"member\"\n}"

response = http.request(request)
puts response.read_body
```
201
403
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
#### Body
application/json

Schema for creating a new member nested under a customer.
The customer is taken from the URL path, so it's not part of the body.
email
string\<email\>
required
The email address of the member.
Example:
`"member@example.com"`
name
string | null
The name of the member.
Maximum string length
: 
`256`
Example:
`"Jane Doe"`
external_id
string | null
The ID of the member in your system. This must be unique within the customer.
Example:
`"usr_1337"`
role
enum\<string\>
default:
member
The role of the member within the customer. To assign or transfer ownership, use the member update endpoint.
Available options
:
`member`
,
`billing_manager`
Example:
`"member"`
#### Response
201
application/json

Member created.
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
