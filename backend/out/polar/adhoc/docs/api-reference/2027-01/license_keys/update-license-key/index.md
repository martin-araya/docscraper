---
title: Update License Key - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/license_keys/update-license-key
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:19.273827Z'
content_hash: d863630d9a6cd8c00b0635115520d8cfcd0f0dee0cdce297f74dc4e4dcf07cd0
breadcrumbs: []
parent: null
order: 677
license: null
---

License Keys

# Update License Key <a id="page-title"></a>

Update a license key.
**Scopes**: `license_keys:write`
PATCH
/
v1
/
license-keys
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.license_keys.update(
    '00000000-0000-4000-8000-000000000000',
    usage=0,
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.licenseKeys.update(
  "00000000-0000-4000-8000-000000000000",
  {
    "usage": 0
  },
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/license-keys/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "usage": 0,
  "limit_activations": 1073741823,
  "limit_usage": 1073741823,
  "expires_at": "2026-01-01T00:00:00.000000Z"
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    usage: 0,
    limit_activations: 1073741823,
    limit_usage: 1073741823,
    expires_at: '2026-01-01T00:00:00.000000Z'
  })
};

fetch('https://api.polar.sh/v1/license-keys/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/license-keys/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'usage' => 0,
    'limit_activations' => 1073741823,
    'limit_usage' => 1073741823,
    'expires_at' => '2026-01-01T00:00:00.000000Z'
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

	url := "https://api.polar.sh/v1/license-keys/{id}"

	payload := strings.NewReader("{\n  \"usage\": 0,\n  \"limit_activations\": 1073741823,\n  \"limit_usage\": 1073741823,\n  \"expires_at\": \"2026-01-01T00:00:00.000000Z\"\n}")

	req, _ := http.NewRequest("PATCH", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/license-keys/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"usage\": 0,\n  \"limit_activations\": 1073741823,\n  \"limit_usage\": 1073741823,\n  \"expires_at\": \"2026-01-01T00:00:00.000000Z\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/license-keys/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"usage\": 0,\n  \"limit_activations\": 1073741823,\n  \"limit_usage\": 1073741823,\n  \"expires_at\": \"2026-01-01T00:00:00.000000Z\"\n}"

response = http.request(request)
puts response.read_body
```
200
401
403
404
422

```json
{
  "id": "<string>",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "organization_id": "<string>",
  "customer_id": "<string>",
  "customer": {
    "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "metadata": {},
    "email_verified": true,
    "type": "individual",
    "name": "John Doe",
    "billing_name": "John Doe",
    "billing_address": {
      "country": "US",
      "line1": "<string>",
      "line2": "<string>",
      "postal_code": "<string>",
      "city": "<string>",
      "state": "<string>"
    },
    "tax_id": {
      "[0]": "<string>"
    },
    "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
    "deleted_at": "2026-01-01T00:00:00.000000Z",
    "first_user_event_at": "2026-01-01T00:00:00.000000Z",
    "avatar_url": "https://www.gravatar.com/avatar/xxx?d=404",
    "external_id": "usr_1337",
    "email": "customer@example.com",
    "locale": "<string>",
    "default_payment_method_id": "<string>"
  },
  "member_id": "<string>",
  "member": {
    "id": "<string>",
    "email": "<string>",
    "external_id": "<string>"
  },
  "benefit_id": "<string>",
  "key": "<string>",
  "display_key": "<string>",
  "status": "granted",
  "limit_activations": 123,
  "usage": 123,
  "limit_usage": 123,
  "validations": 123,
  "last_validated_at": "2026-01-01T00:00:00.000000Z",
  "expires_at": "2026-01-01T00:00:00.000000Z"
}
```

```json
{
  "error": "Unauthorized",
  "detail": "<string>"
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
license_keys:write
pat
license_keys:write
oat

#### Path Parameters
id
string\<uuid4\>
required

#### Body
application/json
status
enum\<string\>
Available options
:
`granted`
,
`revoked`
,
`disabled`
usage
integer
default:
0
Required range
: 
`-2147483648 <= x <= 2147483647`
limit_activations
integer | null
Required range
: 
`0 < x <= 2147483647`
limit_usage
integer | null
Required range
: 
`0 < x <= 2147483647`
expires_at
string\<date-time\> | null
Example:

`"2026-01-01T00:00:00.000000Z"`
#### Response
200
application/json

Successful Response
id
string\<uuid4\>
required
The ID of the object.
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
organization_id
string\<uuid4\>
required
customer_id
string\<uuid4\>
required
customer
LicenseKeyCustomer · object
required
> **Show child attributes**
member_id
string\<uuid4\> | null
required

The ID of the seat member holding this key, if any.
member
LicenseKeyMember · object | null
required
The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly.
> **Show child attributes**
benefit_id
string\<uuid4\>
required

The benefit ID.
key
string
required
display_key
string
required
status
enum\<string\>
required
Available options
:
`granted`
,
`revoked`
,
`disabled`
limit_activations
integer | null
required
usage
integer
required
limit_usage
integer | null
required
validations
integer
required
last_validated_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
expires_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
