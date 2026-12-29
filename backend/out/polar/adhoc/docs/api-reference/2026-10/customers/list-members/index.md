---
title: List Members - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/customers/list-members
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:01.612083Z'
content_hash: 91c4f06151f3cb1e13db0883789dd81a94e9998fd55a6c68d87736e8a339524b
breadcrumbs: []
parent: null
order: 459
license: null
---

Members

# List Members <a id="page-title"></a>

List the members of a customer.
**Scopes**: `members:read` `members:write`
GET
/
v1
/
customers
/
{id}
/
members
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.customers.members.iter_list(
    '00000000-0000-4000-8000-000000000000',
    page=1,
    limit=10,
    sorting=['-created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.customers.members.iterList(
  "00000000-0000-4000-8000-000000000000",
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "-created_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customers/{id}/members \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customers/{id}/members', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/{id}/members",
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

	url := "https://api.polar.sh/v1/customers/{id}/members"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customers/{id}/members")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/{id}/members")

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
  "items": [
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
  ],
  "pagination": {
    "total_count": 123,
    "max_page": 123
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
id
string\<uuid4\>
required

The customer ID.
#### Query Parameters
role
enum\<string\> | null

Filter by member role.
Available options
:
`owner`
,
`billing_manager`
,
`member`
page
integer
default:
1
Page number, defaults to 1.
limit
integer
default:
10
Size of a page, defaults to 10. Maximum is 100.
sorting
enum\<string\>\[\] | null
Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order.
Available options
:
`created_at`
,
`-created_at`
#### Response
200
application/json

Members retrieved.
items
Member · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
