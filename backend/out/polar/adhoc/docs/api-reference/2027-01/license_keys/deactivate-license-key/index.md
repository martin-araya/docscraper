---
title: Deactivate License Key - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/license_keys/deactivate-license-key
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:21.944374Z'
content_hash: 88e10e1b194d8ef1579121e43e3d91de2649240f110fa1b41d7ad412410a676b
breadcrumbs: []
parent: null
order: 681
license: null
---

License Keys

# Deactivate License Key <a id="page-title"></a>

Deactivate a license key instance.
**Scopes**: `license_keys:write`
POST
/
v1
/
license-keys
/
deactivate
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

polar.license_keys.deactivate(
    key='string',
    organization_id='00000000-0000-4000-8000-000000000000',
    activation_id='00000000-0000-4000-8000-000000000000',
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.licenseKeys.deactivate(
  {
    "key": "string",
    "organization_id": "00000000-0000-4000-8000-000000000000",
    "activation_id": "00000000-0000-4000-8000-000000000000"
  },
);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/license-keys/deactivate \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "key": "<string>",
  "organization_id": "<string>",
  "activation_id": "<string>"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({key: '<string>', organization_id: '<string>', activation_id: '<string>'})
};

fetch('https://api.polar.sh/v1/license-keys/deactivate', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/license-keys/deactivate",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'key' => '<string>',
    'organization_id' => '<string>',
    'activation_id' => '<string>'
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

	url := "https://api.polar.sh/v1/license-keys/deactivate"

	payload := strings.NewReader("{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"activation_id\": \"<string>\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/license-keys/deactivate")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"activation_id\": \"<string>\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/license-keys/deactivate")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"activation_id\": \"<string>\"\n}"

response = http.request(request)
puts response.read_body
```
404
422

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
license_keys:write
pat
license_keys:write
oat

#### Body
application/json
key
string
required
organization_id
string\<uuid4\>
required
activation_id
string\<uuid4\>
required

#### Response
204

License key activation deactivated.
