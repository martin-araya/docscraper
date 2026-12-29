---
title: List Benefit Grants - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefits/list-benefit-grants
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:03.638798Z'
content_hash: ba7fbf4a175922223f1a3d33bf8e1a0a7e6a561fc49e5daeb2aa43751b7ed52d
breadcrumbs: []
parent: null
order: 663
license: null
---

Benefits

# List Benefit Grants <a id="page-title"></a>

List the individual grants for a benefit.
It’s especially useful to check if a user has been granted a benefit.
**Scopes**: `benefits:read` `benefits:write`
GET
/
v1
/
benefits
/
{id}
/
grants
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.benefits.iter_grants(
    '00000000-0000-4000-8000-000000000000',
    page=1,
    limit=10,
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.benefits.iterGrants(
  "00000000-0000-4000-8000-000000000000",
  {
    "page": 1,
    "limit": 10
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/benefits/{id}/grants \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/benefits/{id}/grants', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/benefits/{id}/grants",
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

	url := "https://api.polar.sh/v1/benefits/{id}/grants"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/benefits/{id}/grants")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/{id}/grants")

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
      "manually_granted_at": "2026-01-01T00:00:00.000000Z",
      "manually_revoked_at": "2026-01-01T00:00:00.000000Z",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "is_granted": true,
      "is_revoked": true,
      "subscription_id": "<string>",
      "order_id": "<string>",
      "customer_id": "<string>",
      "benefit_id": "<string>",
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
      },
      "benefit": {
        "id": "<string>",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "type": "custom",
        "description": "<string>",
        "selectable": true,
        "deletable": true,
        "is_deleted": true,
        "organization_id": "<string>",
        "external_id": "ext_1337",
        "metadata": {},
        "visibility": "draft",
        "catalog_id": "<string>",
        "is_current": true,
        "properties": {
          "note": "<string>"
        },
        "visibility_configurable": true
      },
      "properties": {
        "account_id": "<string>",
        "guild_id": "<string>",
        "role_id": "<string>",
        "granted_account_id": "<string>"
      },
      "granted_at": "2026-01-01T00:00:00.000000Z",
      "revoked_at": "2026-01-01T00:00:00.000000Z",
      "member_id": "<string>",
      "error": {
        "message": "<string>",
        "type": "<string>",
        "timestamp": "<string>"
      },
      "member": {
        "id": "<string>",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "customer_id": "<string>",
        "email": "member@example.com",
        "name": "Jane Doe",
        "external_id": "usr_1337",
        "role": "owner"
      }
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
benefits:read
pat
benefits:write
pat
benefits:read
oat
benefits:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The benefit ID.
#### Query Parameters
is_granted
boolean | null

Filter by granted status. If `true`, only granted benefits will be returned. If `false`, only revoked benefits will be returned.
customer_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by customer.
The customer ID.
member_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by member.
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
#### Response
200
application/json

Successful Response
items
BenefitGrant · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
