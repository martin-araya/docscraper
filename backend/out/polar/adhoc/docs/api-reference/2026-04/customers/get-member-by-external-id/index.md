---
title: Get Member by External ID - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customers/get-member-by-external-id
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:40.419586Z'
content_hash: 422b2d0bcdfd7c381e3b81ac1293348862e4085ebc2c07beccd7f5c889c0e0af
breadcrumbs: []
parent: null
order: 242
license: null
---

Members

# Get Member by External ID <a id="page-title"></a>

Get a member by external ID for a customer identified by its external ID.
**Scopes**: `members:read` `members:write`
GET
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
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customers.members.get_external(
    'string',
    'string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customers.members.getExternal(
  "string",
  "string",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/external/{external_id}/members/{member_external_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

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
members:read
pat
members:write
pat
members:read
oat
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
#### Response
200
application/json

Member retrieved.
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
