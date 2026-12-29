---
title: Create Benefit - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefits/create-benefit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:22.143332Z'
content_hash: a371038d02e14f7827084955094be240a94cb628dbb80d9617bec87598971741
breadcrumbs: []
parent: null
order: 660
license: null
---

Benefits

# Create Benefit <a id="page-title"></a>

Create a benefit, for example license keys, file downloads or Discord access.
**Scopes**: `benefits:write`
POST
/
v1
/
benefits
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.benefits.create(
    external_id='ext_1337',
    type='custom',
    description='string',
    properties={},
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.benefits.create(
  {
    "external_id": "ext_1337",
    "type": "custom",
    "description": "string",
    "properties": {}
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/benefits/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "type": "custom",
  "description": "<string>",
  "properties": {
    "note": "<string>"
  },
  "external_id": "ext_1337",
  "metadata": {},
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    type: 'custom',
    description: '<string>',
    properties: {note: '<string>'},
    external_id: 'ext_1337',
    metadata: {},
    organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737'
  })
};

fetch('https://api.polar.sh/v1/benefits/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/benefits/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'type' => 'custom',
    'description' => '<string>',
    'properties' => [
        'note' => '<string>'
    ],
    'external_id' => 'ext_1337',
    'metadata' => [

    ],
    'organization_id' => '1dbfc517-0bbf-4301-9ba8-555ca42b9737'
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

	url := "https://api.polar.sh/v1/benefits/"

	payload := strings.NewReader("{\n  \"type\": \"custom\",\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  },\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/benefits/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"type\": \"custom\",\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  },\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"type\": \"custom\",\n  \"description\": \"<string>\",\n  \"properties\": {\n    \"note\": \"<string>\"\n  },\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}"

response = http.request(request)
puts response.read_body
```
201
403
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
  "error": "NotPermitted",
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

#### Body
application/json

Schema to create a benefit of type `custom`.
type
string
required
Allowed value: 
`"custom"`
description
string
required
The description of the benefit. Will be displayed on products having this benefit.
Required string length
: 
`3 - 42`
properties
BenefitCustomCreateProperties · object
required
Properties for creating a benefit of type `custom`.
> **Show child attributes**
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
organization_id
string\<uuid4\> | null

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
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
#### Response
201
application/json

Benefit created.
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
