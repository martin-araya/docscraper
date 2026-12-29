---
title: List Meters - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/meters/list-meters
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:49.441501Z'
content_hash: e065ce73eb7eaaa369fb7e2a3fe1a3733c5278458fb9f12dd815ef6088caeb6e
breadcrumbs: []
parent: null
order: 656
license: null
---

Meters

# List Meters <a id="page-title"></a>

List meters.
**Scopes**: `meters:read` `meters:write`
GET
/
v1
/
meters
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.meters.iter_list(
    page=1,
    limit=10,
    sorting=['name'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.meters.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "name"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/meters/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/meters/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/meters/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/meters/")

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
meters:read
pat
meters:write
pat
meters:read
oat
meters:write
oat

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
external_id
string
string\[\]
Filter by meter external ID.
catalog_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by catalog ID.
catalog_status
enum\<string\>
enum\<string\>\[\]
Filter by catalog status.
Available options
:
`draft`
,
`live`
,
`archived`
query
string | null
Filter by name.
is_archived
boolean | null
Filter on archived meters.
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
Meter · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
