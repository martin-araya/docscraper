---
title: Update Benefit - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/benefits/update-benefit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:01.094081Z'
content_hash: 595f0e71aa3cf495d69c98972a2fde4bce1cc0b960737c43653be6aed503d910
breadcrumbs: []
parent: null
order: 446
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
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.benefits.update(
    '00000000-0000-4000-8000-000000000000',
    type='custom',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.benefits.update(
  "00000000-0000-4000-8000-000000000000",
  {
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
  "metadata": {},
  "description": "<string>",
  "properties": {
    "note": "<string>"
  }
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    type: 'custom',
    metadata: {},
    description: '<string>',
    properties: {note: '<string>'}
  })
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
    'metadata' => [

    ],
    'description' => '<string>',
    'properties' => [
        'note' => '<string>'
    ]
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

	payload := strings.NewReader("{\n  \"type\": \"custom\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  }\n}")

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
  .body("{\n  \"type\": \"custom\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  }\n}")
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
request.body = "{\n  \"type\": \"custom\",\n  \"metadata\": {},\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  }\n}"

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
  "metadata": {},
  "visibility": "draft",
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
string | null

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
BenefitCustomProperties · object | null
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
properties
BenefitCustomProperties · object
required
Properties for a benefit of type `custom`.
> **Show child attributes**
visibility_configurable
boolean
required
read-only
