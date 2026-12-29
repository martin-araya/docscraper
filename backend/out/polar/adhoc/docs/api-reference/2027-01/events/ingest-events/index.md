---
title: Ingest Events - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/events/ingest-events
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:40.381200Z'
content_hash: adf15a45a13dbe0ab7124a259f443d0499ef74c519402fd30a3d485ab2d36f39
breadcrumbs: []
parent: null
order: 651
license: null
---

Events

# Ingest Events <a id="page-title"></a>

Ingest batch of events.
**Scopes**: `events:write`
POST
/
v1
/
events
/
ingest
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.events.ingest(
    events=[{'timestamp': '2026-01-01T00:00:00.000000Z',
      'name': 'string',
      'customer_id': '00000000-0000-4000-8000-000000000000'}],
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.events.ingest(
  {
    "events": [
      {
        "timestamp": "2026-01-01T00:00:00.000000Z",
        "name": "string",
        "customer_id": "00000000-0000-4000-8000-000000000000"
      }
    ]
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/events/ingest \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "events": [
    {
      "name": "<string>",
      "customer_id": "<string>",
      "timestamp": "2026-01-01T00:00:00.000000Z",
      "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
      "external_id": "<string>",
      "parent_id": "<string>",
      "metadata": {},
      "member_id": "<string>"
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
    events: [
      {
        name: '<string>',
        customer_id: '<string>',
        timestamp: '2026-01-01T00:00:00.000000Z',
        organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
        external_id: '<string>',
        parent_id: '<string>',
        metadata: {},
        member_id: '<string>'
      }
    ]
  })
};

fetch('https://api.polar.sh/v1/events/ingest', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/events/ingest",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'events' => [
        [
                'name' => '<string>',
                'customer_id' => '<string>',
                'timestamp' => '2026-01-01T00:00:00.000000Z',
                'organization_id' => '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
                'external_id' => '<string>',
                'parent_id' => '<string>',
                'metadata' => [

                ],
                'member_id' => '<string>'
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

	url := "https://api.polar.sh/v1/events/ingest"

	payload := strings.NewReader("{\n  \"events\": [\n    {\n      \"name\": \"<string>\",\n      \"customer_id\": \"<string>\",\n      \"timestamp\": \"2026-01-01T00:00:00.000000Z\",\n      \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n      \"external_id\": \"<string>\",\n      \"parent_id\": \"<string>\",\n      \"metadata\": {},\n      \"member_id\": \"<string>\"\n    }\n  ]\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/events/ingest")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"events\": [\n    {\n      \"name\": \"<string>\",\n      \"customer_id\": \"<string>\",\n      \"timestamp\": \"2026-01-01T00:00:00.000000Z\",\n      \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n      \"external_id\": \"<string>\",\n      \"parent_id\": \"<string>\",\n      \"metadata\": {},\n      \"member_id\": \"<string>\"\n    }\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/events/ingest")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"events\": [\n    {\n      \"name\": \"<string>\",\n      \"customer_id\": \"<string>\",\n      \"timestamp\": \"2026-01-01T00:00:00.000000Z\",\n      \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n      \"external_id\": \"<string>\",\n      \"parent_id\": \"<string>\",\n      \"metadata\": {},\n      \"member_id\": \"<string>\"\n    }\n  ]\n}"

response = http.request(request)
puts response.read_body
```
200
403
422

```json
{
  "inserted": 123,
  "duplicates": 0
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
events:write
pat
events:write
oat

#### Body
application/json
events
(EventCreateCustomer · object | EventCreateExternalCustomer · object)\[\]
required

List of events to ingest.
> **Show child attributes**

#### Response
200
application/json

Successful Response
inserted
integer
required
Number of events inserted.
duplicates
integer
default:
0
Number of duplicate events skipped.
