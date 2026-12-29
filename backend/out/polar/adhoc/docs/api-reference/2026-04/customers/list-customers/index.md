---
title: List Customers - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customers/list-customers
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:43.812428Z'
content_hash: 27a1e39d80a9e2ce4d82f320c8d0c790e57f03856457b029ab3b018a345da038
breadcrumbs: []
parent: null
order: 167
license: null
---

Customers

# List Customers <a id="page-title"></a>

List customers.
**Scopes**: `customers:read` `customers:write`
GET
/
v1
/
customers
/
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.customers.iter_list(
    page=1,
    limit=10,
    sorting=['-created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.customers.iterList(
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
  --url https://api.polar.sh/v1/customers/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customers/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/",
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

	url := "https://api.polar.sh/v1/customers/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customers/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
422

```json
{
  "items": [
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
  ],
  "pagination": {
    "total_count": 123,
    "max_page": 123
  }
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

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
email
string | null
Filter by exact email.
query
string | null
Filter by name, email, or external ID.
active
boolean | null
Filter by active customers, i.e. customers with at least one trialing, active or past\_due subscription.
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
,
`email`
,
`-email`
,
`name`
,
`-name`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
items
(CustomerIndividual · object | CustomerTeam · object)\[\]
required
A customer in an organization.
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
