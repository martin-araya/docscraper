---
title: Activate License Key - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/activate-license-key
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:32.657076Z'
content_hash: d223c082b0a7751e21c558ae17daa743ca31dc22043da54cd96472457a11a577
breadcrumbs: []
parent: null
order: 744
license: null
---

License Keys

# Activate License Key <a id="page-title"></a>

Activate a license key instance.
>
> This endpoint doesn’t require authentication and can be safely used on a public
client, like a desktop application or a mobile app.
If you plan to validate a license key on a server, use the `/v1/license-keys/activate`
endpoint instead.
POST
/
v1
/
customer-portal
/
license-keys
/
activate
Try it
Python

Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.license_keys.activate(
    key='string',
    organization_id='00000000-0000-4000-8000-000000000000',
    label='string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.licenseKeys.activate(
  {
    "key": "string",
    "organization_id": "00000000-0000-4000-8000-000000000000",
    "label": "string"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customer-portal/license-keys/activate \
  --header 'Content-Type: application/json' \
  --data '
{
  "key": "<string>",
  "organization_id": "<string>",
  "label": "<string>",
  "conditions": {},
  "meta": {}
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    key: '<string>',
    organization_id: '<string>',
    label: '<string>',
    conditions: {},
    meta: {}
  })
};

fetch('https://api.polar.sh/v1/customer-portal/license-keys/activate', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/license-keys/activate",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'key' => '<string>',
    'organization_id' => '<string>',
    'label' => '<string>',
    'conditions' => [

    ],
    'meta' => [

    ]
  ]),
  CURLOPT_HTTPHEADER => [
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

	url := "https://api.polar.sh/v1/customer-portal/license-keys/activate"

	payload := strings.NewReader("{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"label\": \"<string>\",\n  \"conditions\": {},\n  \"meta\": {}\n}")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customer-portal/license-keys/activate")
  .header("Content-Type", "application/json")
  .body("{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"label\": \"<string>\",\n  \"conditions\": {},\n  \"meta\": {}\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/license-keys/activate")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Content-Type"] = 'application/json'
request.body = "{\n  \"key\": \"<string>\",\n  \"organization_id\": \"<string>\",\n  \"label\": \"<string>\",\n  \"conditions\": {},\n  \"meta\": {}\n}"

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
  "license_key_id": "<string>",
  "label": "<string>",
  "meta": {},
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "license_key": {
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
    "expires_at": "2026-01-01T00:00:00.000000Z",
    "subscription_id": "<string>",
    "subscription": {
      "id": "<string>",
      "status": "active",
      "current_period_start": "2026-01-01T00:00:00.000000Z",
      "current_period_end": "2026-01-01T00:00:00.000000Z",
      "cancel_at_period_end": true,
      "ends_at": "2026-01-01T00:00:00.000000Z"
    },
    "order_id": "<string>",
    "order": {
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "status": "paid",
      "paid": true
    }
  }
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

> [!NOTE]
> You only need to use this endpoint if you have device **activations** enabled on the license key benefit. You then use this endpoint to reserve an allocation for a specific device. Store the unique activation ID from the response on the device and use it as extra validation in the [/validate](/docs/api-reference/customer_portal/validate-license-key) endpoint.
> Not using **activations**? Just use the [/validate](/docs/api-reference/customer_portal/validate-license-key) endpoint directly instead.

#### Body
application/json
key
string
required
organization_id
string\<uuid4\>
required
label
string
required
conditions
Conditions · object

Key-value object allowing you to set conditions that must match when validating the license key.
The key must be a string with a maximum length of 40 characters.
The value must be either:
- A string with a maximum length of 500 characters
- An integer
- A floating-point number
- A boolean

You can store up to 50 key-value pairs.
> **Show child attributes**
meta
Meta · object

Key-value object allowing you to store additional information about the activation
The key must be a string with a maximum length of 40 characters.
The value must be either:
- A string with a maximum length of 500 characters
- An integer
- A floating-point number
- A boolean

You can store up to 50 key-value pairs.
> **Show child attributes**

#### Response
200
application/json

Successful Response
id
string\<uuid4\>
required
license_key_id
string\<uuid4\>
required
label
string
required
meta
Meta · object
required
> **Show child attributes**
created_at
string\<date-time\>
required
Example:

`"2026-01-01T00:00:00.000000Z"`
modified_at
string\<date-time\> | null
required
Example:
`"2026-01-01T00:00:00.000000Z"`
license_key
GrantedLicenseKey · object
required
> **Show child attributes**
