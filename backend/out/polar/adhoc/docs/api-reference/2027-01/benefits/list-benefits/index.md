---
title: List Benefits - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefits/list-benefits
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:51.639391Z'
content_hash: 204b4309b2aa36167eef5b1b40e712a641f683adcd02f0b35e73d3643072997d
breadcrumbs: []
parent: null
order: 662
license: null
---

Benefits

# List Benefits <a id="page-title"></a>

List benefits.
**Scopes**: `benefits:read` `benefits:write`
GET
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

for item in polar.benefits.iter_list(
    page=1,
    limit=10,
    sorting=['-created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.benefits.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "-created_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/benefits/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://api.polar.sh/v1/benefits/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/benefits/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/")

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
benefits:read
pat
benefits:write
pat
benefits:read
oat
benefits:write
oat

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
type
enum\<string\>
enum\<string\>\[\]
Filter by benefit type.
Available options
:
`custom`
,
`discord`
,
`github_repository`
,
`downloadables`
,
`license_keys`
,
`meter_credit`
,
`feature_flag`
,
`slack_shared_channel`
id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by benefit IDs.
The benefit ID.
external_id
string
string\[\]
Filter by benefit external ID.
exclude_id
string\<uuid4\>
string\<uuid4\>\[\]
Exclude benefits with these IDs.
The benefit ID.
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
Filter by description.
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
`description`
,
`-description`
,
`type`
,
`-type`
,
`user_order`
,
`-user_order`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
items
(BenefitCustom · object | BenefitDiscord · object | BenefitGitHubRepository · object | BenefitDownloadables · object | BenefitLicenseKeys · object | BenefitMeterCredit · object | BenefitFeatureFlag · object | BenefitSlackSharedChannel · object)\[\]
required
A benefit of type `custom`.
Use it to grant any kind of benefit that doesn't fit in the other types.
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
