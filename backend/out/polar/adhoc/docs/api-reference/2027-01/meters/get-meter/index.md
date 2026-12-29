---
title: Get Meter - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/meters/get-meter
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:53.358692Z'
content_hash: 69b785298011c42820bc6cc903931b80843ae529a9c970f9e332ec0cc31fa495
breadcrumbs: []
parent: null
order: 655
license: null
---

Meters

# Get Meter <a id="page-title"></a>

Get a meter by ID.
**Scopes**: `meters:read` `meters:write`
GET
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

response = polar.meters.get(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.meters.get(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/meters/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/meters/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/meters/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/meters/{id}")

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
meters:read
pat
meters:write
pat
meters:read
oat
meters:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The meter ID.
#### Response
200
application/json

Successful Response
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
