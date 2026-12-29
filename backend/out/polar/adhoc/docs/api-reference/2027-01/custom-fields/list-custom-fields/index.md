---
title: List Custom Fields - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/custom-fields/list-custom-fields
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:12.446227Z'
content_hash: 563c442777247efeffd89d8c2112c7e38516f219b4637711bfbb9416f901fef5
breadcrumbs: []
parent: null
order: 604
license: null
---

Custom Checkout Fields

# List Custom Fields <a id="page-title"></a>

List custom fields.
**Scopes**: `custom_fields:read` `custom_fields:write`
GET
/
v1
/
custom-fields
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.custom_fields.iter_list(
    page=1,
    limit=10,
    sorting=['slug'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.customFields.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "slug"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/custom-fields/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/custom-fields/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/custom-fields/",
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

	url := "https://api.polar.sh/v1/custom-fields/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/custom-fields/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/custom-fields/")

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
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "metadata": {},
      "type": "text",
      "slug": "<string>",
      "name": "<string>",
      "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
      "catalog_id": "<string>",
      "is_current": true,
      "properties": {
        "form_label": "<string>",
        "form_help_text": "<string>",
        "form_placeholder": "<string>",
        "textarea": true,
        "min_length": 1073741823,
        "max_length": 1073741823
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
custom_fields:read
pat
custom_fields:write
pat
custom_fields:read
oat
custom_fields:write
oat

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
query
string | null
Filter by custom field name or slug.
type
enum\<string\>
enum\<string\>\[\]
Filter by custom field type.
Available options
:
`text`
,
`number`
,
`date`
,
`checkbox`
,
`select`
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
`slug`
,
`-slug`
,
`name`
,
`-name`
,
`type`
,
`-type`
#### Response
200
application/json

Successful Response
items
(CustomFieldText · object | CustomFieldNumber · object | CustomFieldDate · object | CustomFieldCheckbox · object | CustomFieldSelect · object)\[\]
required
Schema for a custom field of type text.
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
