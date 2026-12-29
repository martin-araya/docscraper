---
title: Update Meter - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/meters/update-meter
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:09.301875Z'
content_hash: 0c2bc6f4de440a92954486dc4851bf67da0fb6990debf272ff17743301facf95
breadcrumbs: []
parent: null
order: 657
license: null
---

Meters

# Update Meter <a id="page-title"></a>

Update a meter.
**Scopes**: `meters:write`
PATCH
/
v1
/
meters
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.meters.update(
    '00000000-0000-4000-8000-000000000000',
    external_id='ext_1337',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.meters.update(
  "00000000-0000-4000-8000-000000000000",
  {
    "external_id": "ext_1337"
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/meters/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "external_id": "ext_1337",
  "metadata": {},
  "name": "<string>",
  "custom_label": "<string>",
  "custom_multiplier": 1,
  "aggregation": {
    "func": "count"
  },
  "is_archived": true
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    external_id: 'ext_1337',
    metadata: {},
    name: '<string>',
    custom_label: '<string>',
    custom_multiplier: 1,
    aggregation: {func: 'count'},
    is_archived: true
  })
};

fetch('https://api.polar.sh/v1/meters/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/meters/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'external_id' => 'ext_1337',
    'metadata' => [

    ],
    'name' => '<string>',
    'custom_label' => '<string>',
    'custom_multiplier' => 1,
    'aggregation' => [
        'func' => 'count'
    ],
    'is_archived' => true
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

	url := "https://api.polar.sh/v1/meters/{id}"

	payload := strings.NewReader("{\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"name\": \"<string>\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"is_archived\": true\n}")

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
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/meters/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"name\": \"<string>\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"is_archived\": true\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/meters/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"external_id\": \"ext_1337\",\n  \"metadata\": {},\n  \"name\": \"<string>\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"is_archived\": true\n}"

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "external_id": "ext_1337",
  "metadata": {},
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "name": "<string>",
  "unit": "scalar",
  "filter": {
    "conjunction": "and",
    "clauses": [
      {
        "property": "<string>",
        "operator": "eq",
        "value": "<string>"
      }
    ]
  },
  "aggregation": {
    "func": "count"
  },
  "organization_id": "<string>",
  "catalog_id": "<string>",
  "is_current": true,
  "custom_label": "<string>",
  "custom_multiplier": 123,
  "archived_at": "2026-01-01T00:00:00.000000Z"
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
meters:write
pat
meters:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The meter ID.
#### Body
application/json
external_id
string | null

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
name
string

The name of the meter. Will be shown on customer's invoices and usage.
Required string length
: 
`3 - 128`
unit
enum\<string\>
The unit of the meter.
Available options
:
`scalar`
,
`token`
,
`custom`
custom_label
string | null
The label for the custom unit. Required when unit is 'custom'.
Maximum string length
: 
`32`
custom_multiplier
integer | null
The multiplier to convert from base unit to display scale. Required when unit is 'custom'.
Required range
: 
`x > 0`
filter
Filter · object
The filter to apply on events that'll be used to calculate the meter.
> **Show child attributes**
aggregation
CountAggregation · object

The aggregation to apply on the filtered events to calculate the meter.
> **Show child attributes**
is_archived
boolean

Whether the meter is archived. Archived meters are no longer used for billing.
#### Response
200
application/json

Meter updated.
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
id
string\<uuid4\>
required
The ID of the object.
name
string
required
The name of the meter. Will be shown on customer's invoices and usage.
unit
enum\<string\>
required
The unit of the meter.
Available options
:
`scalar`
,
`token`
,
`custom`
filter
Filter · object
required
The filter to apply on events that'll be used to calculate the meter.
> **Show child attributes**
aggregation
CountAggregation · object
required

The aggregation to apply on the filtered events to calculate the meter.
> **Show child attributes**
organization_id
string\<uuid4\>
required

The ID of the organization owning the meter.
catalog_id
string\<uuid4\> | null
required
ID of the catalog that introduced this version of the meter. None for meters not managed by declarative config.
is_current
boolean
required
Whether this is the current version of the meter.
custom_label
string | null
The label for the custom unit.
custom_multiplier
integer | null
The multiplier to convert from base unit to display scale.
archived_at
string\<date-time\> | null
Whether the meter is archived and the time it was archived.
Example:
`"2026-01-01T00:00:00.000000Z"`
