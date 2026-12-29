---
title: Update Benefit - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefits/update-benefit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:21.235261Z'
content_hash: d45a427d098b32e77b2ff2850c27765c38d493290d8a563e70585c71f9905365
breadcrumbs: []
parent: null
order: 668
license: null
---

Benefits

# Update Benefit <a id="page-title"></a>

Update a benefit.
**Scopes**: `benefits:write`
PATCH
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

response = polar.benefits.update(
    '00000000-0000-4000-8000-000000000000',
    external_id='ext_1337',
    type='custom',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.benefits.update(
  "00000000-0000-4000-8000-000000000000",
  {
    "external_id": "ext_1337",
    "type": "custom"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/benefits/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "type": "custom",
  "external_id": "ext_1337",
  "metadata": {},
  "description": "<string>"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({type: 'custom', external_id: 'ext_1337', metadata: {}, description: '<string>'})
};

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
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'type' => 'custom',
    'external_id' => 'ext_1337',
    'metadata' => [

    ],
    'description' => '<string>'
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

	url := "https://api.polar.sh/v1/benefits/{id}"

	payload := strings.NewReader("{\n  \"type\": \"custom\",\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/benefits/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"type\": \"custom\",\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"type\": \"custom\",\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"description\": \"<string>\"\n}"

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
benefits:write
pat
benefits:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The benefit ID.
#### Body
application/json

type
string
required
Allowed value: 
`"custom"`
external_id
string
An ID from your own system to reference this resource. It must be unique within the organization for this type of resource. It must start with a letter or digit and contain only letters, digits, `_`, `-`, `.` and `:`.
Pattern: 
`^[A-Za-z0-9][A-Za-z0-9._:-]*$`
Example:
`"ext_1337"`
metadata
Metadata · object
Key-value object allowing you to store additional information.
The key must be a string with a maximum length of 40 characters.
The value must be either:
- A string with a maximum length of 500 characters
- An integer
- A floating-point number
- A boolean

You can store up to 50 key-value pairs.
> **Show child attributes**
description
string

The description of the benefit. Will be displayed on products having this benefit.
Required string length
: 
`3 - 42`
visibility
enum\<string\> | null
The visibility of the benefit in the customer portal.
Available options
:
`draft`
,
`private`
,
`public`
properties
BenefitCustomProperties · object
Properties for a benefit of type `custom`.
> **Show child attributes**

#### Response
200
application/json

Benefit updated.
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
