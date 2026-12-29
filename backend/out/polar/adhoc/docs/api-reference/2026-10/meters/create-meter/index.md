---
title: Create Meter - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/meters/create-meter
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:32.422522Z'
content_hash: ce876a48866f4e1bc2230a0dad2387018386b2e496b9516a6ad38c62d507f044
breadcrumbs: []
parent: null
order: 436
license: null
---

Meters

# Create Meter <a id="page-title"></a>

Create a meter.
**Scopes**: `meters:write`
POST
/
v1
/
meters
/
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.meters.create(
    name='string',
    filter={'conjunction': 'and',
     'clauses': [{'property': 'string',
                  'operator': 'eq',
                  'value': 'string'}]},
    aggregation={'func': 'count'},
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.meters.create(
  {
    "name": "string",
    "filter": {
      "conjunction": "and",
      "clauses": [
        {
          "property": "string",
          "operator": "eq",
          "value": "string"
        }
      ]
    },
    "aggregation": {
      "func": "count"
    }
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/meters/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "<string>",
  "filter": {
    "clauses": [
      {
        "property": "<string>",
        "value": "<string>"
      }
    ]
  },
  "aggregation": {
    "func": "count"
  },
  "metadata": {},
  "unit": "scalar",
  "custom_label": "<string>",
  "custom_multiplier": 1,
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: '<string>',
    filter: {clauses: [{property: '<string>', value: '<string>'}]},
    aggregation: {func: 'count'},
    metadata: {},
    unit: 'scalar',
    custom_label: '<string>',
    custom_multiplier: 1,
    organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737'
  })
};

fetch('https://api.polar.sh/v1/meters/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/meters/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => '<string>',
    'filter' => [
        'clauses' => [
                [
                                'property' => '<string>',
                                'value' => '<string>'
                ]
        ]
    ],
    'aggregation' => [
        'func' => 'count'
    ],
    'metadata' => [

    ],
    'unit' => 'scalar',
    'custom_label' => '<string>',
    'custom_multiplier' => 1,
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

	url := "https://api.polar.sh/v1/meters/"

	payload := strings.NewReader("{\n  \"name\": \"<string>\",\n  \"filter\": {\n    \"clauses\": [\n      {\n        \"property\": \"<string>\",\n        \"value\": \"<string>\"\n      }\n    ]\n  },\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"metadata\": {},\n  \"unit\": \"scalar\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/meters/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"<string>\",\n  \"filter\": {\n    \"clauses\": [\n      {\n        \"property\": \"<string>\",\n        \"value\": \"<string>\"\n      }\n    ]\n  },\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"metadata\": {},\n  \"unit\": \"scalar\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/meters/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"<string>\",\n  \"filter\": {\n    \"clauses\": [\n      {\n        \"property\": \"<string>\",\n        \"value\": \"<string>\"\n      }\n    ]\n  },\n  \"aggregation\": {\n    \"func\": \"count\"\n  },\n  \"metadata\": {},\n  \"unit\": \"scalar\",\n  \"custom_label\": \"<string>\",\n  \"custom_multiplier\": 1,\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\"\n}"

response = http.request(request)
puts response.read_body
```
201
422

```json
{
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
  "custom_label": "<string>",
  "custom_multiplier": 123,
  "archived_at": "2026-01-01T00:00:00.000000Z"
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

#### Body
application/json
name
string
required

The name of the meter. Will be shown on customer's invoices and usage.
Required string length
: 
`3 - 128`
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
unit
enum\<string\>
default:
scalar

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
The label for the custom unit, e.g. 'request'. Required when unit is 'custom'.
Maximum string length
: 
`32`
custom_multiplier
integer | null
The multiplier to convert from the base unit to display scale, e.g. 1000 to display per 1000 units. Defaults to 1 when not provided.
Required range
: 
`x > 0`
organization_id
string\<uuid4\> | null
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Response
201
application/json

Meter created.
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
