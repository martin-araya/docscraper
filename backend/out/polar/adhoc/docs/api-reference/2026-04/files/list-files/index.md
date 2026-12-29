---
title: List Files - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/files/list-files
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:55.741983Z'
content_hash: 6d8cef60f4b2aa48404b53d44021a8b807460ad8475ac06759cc11a83e847c35
breadcrumbs: []
parent: null
order: 252
license: null
---

Files

# List Files <a id="page-title"></a>

List files.
**Scopes**: `files:read` `files:write`
GET
/
v1
/
files
/
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.files.iter_list(
    page=1,
    limit=10,
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.files.iterList(
  {
    "page": 1,
    "limit": 10
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/files/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/files/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/files/",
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

	url := "https://api.polar.sh/v1/files/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/files/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/files/")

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
      "organization_id": "<string>",
      "name": "<string>",
      "path": "<string>",
      "mime_type": "<string>",
      "size": 123,
      "storage_version": "<string>",
      "checksum_etag": "<string>",
      "checksum_sha256_base64": "<string>",
      "checksum_sha256_hex": "<string>",
      "last_modified_at": "2026-01-01T00:00:00.000000Z",
      "version": "<string>",
      "service": "downloadable",
      "is_uploaded": true,
      "created_at": "2026-01-01T00:00:00.000000Z",
      "flagged_malicious_at": "2026-01-01T00:00:00.000000Z",
      "size_readable": "<string>"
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
files:read
pat
files:write
pat
files:read
oat
files:write
oat

#### Query Parameters
organization_id
string\<uuid4\>
string\<uuid4\>\[\]

Filter by organization ID.
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
ids
string\<uuid4\>
string\<uuid4\>\[\]
Filter by file ID.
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
#### Response
200
application/json

Successful Response
items
(DownloadableFileRead · object | ProductMediaFileRead · object | OrganizationAvatarFileRead · object | SupportCaseAttachmentFileRead · object)\[\]
required
File to be associated with the downloadables benefit.
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
