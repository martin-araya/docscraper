---
title: Get Benefit - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefits/get-benefit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:13.071927Z'
content_hash: bee4bfee22c6704f36e71172c98ea2533154a7c3db82a64072185929925983d9
breadcrumbs: []
parent: null
order: 661
license: null
---

Benefits

# Get Benefit <a id="page-title"></a>

Get a benefit by ID.
**Scopes**: `benefits:read` `benefits:write`
GET
/
v1
/
benefits
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.benefits.get(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.benefits.get(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/benefits/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/benefits/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/benefits/{id}",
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

	url := "https://api.polar.sh/v1/benefits/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/benefits/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/{id}")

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
#### Response
200
application/json

Successful Response
A benefit of type `custom`.
Use it to grant any kind of benefit that doesn't fit in the other types.
id
string\<uuid4\>
required
The ID of the benefit.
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
type
string
required
Allowed value: 
`"custom"`
description
string
required
The description of the benefit.
selectable
boolean
required
Whether the benefit is selectable when creating a product.
deletable
boolean
required
Whether the benefit is deletable.
is_deleted
boolean
required
Whether the benefit is deleted.
organization_id
string\<uuid4\>
required
The ID of the organization owning the benefit.
external_id
string | null
required
An ID from your own system to reference this resource. It must be unique within the organization for this type of resource.
Example:
`"ext_1337"`
metadata
object
required
> **Show child attributes**
visibility
enum\<string\>
required

The visibility of the benefit in the customer portal.
Available options
:
`draft`
,
`private`
,
`public`
catalog_id
string\<uuid4\> | null
required
ID of the catalog that introduced this version of the benefit. None for benefits not managed by declarative config.
is_current
boolean
required
Whether this is the current version of the benefit.
properties
BenefitCustomProperties · object
required
Properties for a benefit of type `custom`.
> **Show child attributes**
visibility_configurable
boolean
required
read-only
