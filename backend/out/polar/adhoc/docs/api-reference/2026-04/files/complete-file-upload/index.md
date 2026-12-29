---
title: Complete File Upload - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/files/complete-file-upload
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:38.794609Z'
content_hash: 257f2dad1d94c2700f85b895a9b53272d91b5fdcf886213e22d053a8712ffb2e
breadcrumbs: []
parent: null
order: 255
license: null
---

Files

# Complete File Upload <a id="page-title"></a>

Complete a file upload.
**Scopes**: `files:write`
POST
/
v1
/
files
/
{id}
/
uploaded
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.files.uploaded(
    '00000000-0000-4000-8000-000000000000',
    id='string',
    path='string',
    parts=[{'number': 1,
      'checksum_etag': 'string',
      'checksum_sha256_base64': 'string'}],
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.files.uploaded(
  "00000000-0000-4000-8000-000000000000",
  {
    "id": "string",
    "path": "string",
    "parts": [
      {
        "number": 1,
        "checksum_etag": "string",
        "checksum_sha256_base64": "string"
      }
    ]
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/files/{id}/uploaded \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "id": "<string>",
  "path": "<string>",
  "parts": [
    {
      "number": 123,
      "checksum_etag": "<string>",
      "checksum_sha256_base64": "<string>"
    }
  ]
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    id: '<string>',
    path: '<string>',
    parts: [{number: 123, checksum_etag: '<string>', checksum_sha256_base64: '<string>'}]
  })
};

fetch('https://api.polar.sh/v1/files/{id}/uploaded', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/files/{id}/uploaded",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'id' => '<string>',
    'path' => '<string>',
    'parts' => [
        [
                'number' => 123,
                'checksum_etag' => '<string>',
                'checksum_sha256_base64' => '<string>'
        ]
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

	url := "https://api.polar.sh/v1/files/{id}/uploaded"

	payload := strings.NewReader("{\n  \"id\": \"<string>\",\n  \"path\": \"<string>\",\n  \"parts\": [\n    {\n      \"number\": 123,\n      \"checksum_etag\": \"<string>\",\n      \"checksum_sha256_base64\": \"<string>\"\n    }\n  ]\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/files/{id}/uploaded")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"id\": \"<string>\",\n  \"path\": \"<string>\",\n  \"parts\": [\n    {\n      \"number\": 123,\n      \"checksum_etag\": \"<string>\",\n      \"checksum_sha256_base64\": \"<string>\"\n    }\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/files/{id}/uploaded")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"id\": \"<string>\",\n  \"path\": \"<string>\",\n  \"parts\": [\n    {\n      \"number\": 123,\n      \"checksum_etag\": \"<string>\",\n      \"checksum_sha256_base64\": \"<string>\"\n    }\n  ]\n}"

response = http.request(request)
puts response.read_body
```
200
403
404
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
  "version": "<string>",
  "service": "downloadable",
  "is_uploaded": true,
  "created_at": "2026-01-01T00:00:00.000000Z",
  "flagged_malicious_at": "2026-01-01T00:00:00.000000Z",
  "size_readable": "<string>"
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
files:write
pat
files:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The file ID.
#### Body
application/json
id
string
required
path
string
required
parts
S3FileUploadCompletedPart · object\[\]
required

> **Show child attributes**

#### Response
200
application/json

File upload completed.
File to be associated with the downloadables benefit.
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
version
string | null
required
service
string
required
Allowed value: 
`"downloadable"`
is_uploaded
boolean
required
created_at
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
flagged_malicious_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
size_readable
string
required
read-only
