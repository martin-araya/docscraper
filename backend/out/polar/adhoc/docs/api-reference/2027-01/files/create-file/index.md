---
title: Create File - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/files/create-file
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:24.559099Z'
content_hash: ae36c58527ca09d0fa2a542c90e63406526b213d8129fb58af00f3c9c0c587f8
breadcrumbs: []
parent: null
order: 699
license: null
---

Files

# Create File <a id="page-title"></a>

Create a file.
**Scopes**: `files:write`
POST
/
v1
/
files
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.files.create(
    name='string',
    mime_type='string',
    size=1,
    upload={'parts': [{'number': 1, 'chunk_start': 1, 'chunk_end': 1}]},
    service='downloadable',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.files.create(
  {
    "name": "string",
    "mime_type": "string",
    "size": 1,
    "upload": {
      "parts": [
        {
          "number": 1,
          "chunk_start": 1,
          "chunk_end": 1
        }
      ]
    },
    "service": "downloadable"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/files/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "<string>",
  "mime_type": "<string>",
  "size": 123,
  "upload": {
    "parts": [
      {
        "number": 123,
        "chunk_start": 123,
        "chunk_end": 123,
        "checksum_sha256_base64": "<string>"
      }
    ]
  },
  "service": "downloadable",
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "checksum_sha256_base64": "<string>",
  "version": "<string>"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: '<string>',
    mime_type: '<string>',
    size: 123,
    upload: {
      parts: [
        {
          number: 123,
          chunk_start: 123,
          chunk_end: 123,
          checksum_sha256_base64: '<string>'
        }
      ]
    },
    service: 'downloadable',
    organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    checksum_sha256_base64: '<string>',
    version: '<string>'
  })
};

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
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => '<string>',
    'mime_type' => '<string>',
    'size' => 123,
    'upload' => [
        'parts' => [
                [
                                'number' => 123,
                                'chunk_start' => 123,
                                'chunk_end' => 123,
                                'checksum_sha256_base64' => '<string>'
                ]
        ]
    ],
    'service' => 'downloadable',
    'organization_id' => '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    'checksum_sha256_base64' => '<string>',
    'version' => '<string>'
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

	url := "https://api.polar.sh/v1/files/"

	payload := strings.NewReader("{\n  \"name\": \"<string>\",\n  \"mime_type\": \"<string>\",\n  \"size\": 123,\n  \"upload\": {\n    \"parts\": [\n      {\n        \"number\": 123,\n        \"chunk_start\": 123,\n        \"chunk_end\": 123,\n        \"checksum_sha256_base64\": \"<string>\"\n      }\n    ]\n  },\n  \"service\": \"downloadable\",\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"checksum_sha256_base64\": \"<string>\",\n  \"version\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/files/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"<string>\",\n  \"mime_type\": \"<string>\",\n  \"size\": 123,\n  \"upload\": {\n    \"parts\": [\n      {\n        \"number\": 123,\n        \"chunk_start\": 123,\n        \"chunk_end\": 123,\n        \"checksum_sha256_base64\": \"<string>\"\n      }\n    ]\n  },\n  \"service\": \"downloadable\",\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"checksum_sha256_base64\": \"<string>\",\n  \"version\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/files/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"<string>\",\n  \"mime_type\": \"<string>\",\n  \"size\": 123,\n  \"upload\": {\n    \"parts\": [\n      {\n        \"number\": 123,\n        \"chunk_start\": 123,\n        \"chunk_end\": 123,\n        \"checksum_sha256_base64\": \"<string>\"\n      }\n    ]\n  },\n  \"service\": \"downloadable\",\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"checksum_sha256_base64\": \"<string>\",\n  \"version\": \"<string>\"\n}"

response = http.request(request)
puts response.read_body
```
201
422

```json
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
  "upload": {
    "id": "<string>",
    "path": "<string>",
    "parts": [
      {
        "number": 123,
        "chunk_start": 123,
        "chunk_end": 123,
        "url": "<string>",
        "expires_at": "2026-01-01T00:00:00.000000Z",
        "checksum_sha256_base64": "<string>",
        "headers": {}
      }
    ]
  },
  "version": "<string>",
  "service": "downloadable",
  "size_readable": "<string>",
  "is_uploaded": false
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
files:write
pat
files:write
oat

#### Body
application/json

Schema to create a file to be associated with the downloadables benefit.
name
string
required
mime_type
string
required
size
integer
required
upload
S3FileCreateMultipart · object
required
> **Show child attributes**
service
string
required
Allowed value: 
`"downloadable"`
organization_id
string\<uuid4\> | null

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
checksum_sha256_base64
string | null
version
string | null
#### Response
201
application/json

File created.
id
string\<uuid4\>
required
The ID of the object.
organization_id
string\<uuid4\>
required
name
string
required
path
string
required
mime_type
string
required
size
integer
required
storage_version
string | null
required
checksum_etag
string | null
required
checksum_sha256_base64
string | null
required
checksum_sha256_hex
string | null
required
last_modified_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
upload
S3FileUploadMultipart · object
required
> **Show child attributes**
version
string | null
required
service
enum\<string\>
required
Available options
:
`downloadable`
,
`product_media`
,
`organization_avatar`
,
`support_case_attachment`
size_readable
string
required
read-only
is_uploaded
boolean
default:
false
