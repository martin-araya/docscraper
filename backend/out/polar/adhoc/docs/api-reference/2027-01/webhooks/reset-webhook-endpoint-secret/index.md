---
title: Reset Webhook Endpoint Secret - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/webhooks/reset-webhook-endpoint-secret
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:45.257812Z'
content_hash: f9652f090e664b2d219da8819c666c1fd385c3ce73fdee5dd13f7ef133168272
breadcrumbs: []
parent: null
order: 809
license: null
---

API Endpoints

# Reset Webhook Endpoint Secret <a id="page-title"></a>

Regenerate a webhook endpoint secret.
**Scopes**: `webhooks:write`
PATCH
/
v1
/
webhooks
/
endpoints
/
{id}
/
secret
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.webhooks.reset_webhook_endpoint_secret(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.webhooks.resetWebhookEndpointSecret(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/webhooks/endpoints/{id}/secret \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'PATCH', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/webhooks/endpoints/{id}/secret', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/webhooks/endpoints/{id}/secret",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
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

	url := "https://api.polar.sh/v1/webhooks/endpoints/{id}/secret"

	req, _ := http.NewRequest("PATCH", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/webhooks/endpoints/{id}/secret")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/webhooks/endpoints/{id}/secret")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "external_id": "ext_1337",
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "url": "https://webhook.site/cb791d80-f26e-4f8c-be88-6e56054192b0",
  "api_version": "<string>",
  "format": "raw",
  "secret": "whsec_ovyN6cPrTv56AApvzCaJno08SSmGJmgbWilb33N2JuK",
  "organization_id": "<string>",
  "events": [
    "checkout.created"
  ],
  "enabled": true,
  "uses_standard_webhook_signature": true,
  "name": "<string>"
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
webhooks:write
pat
webhooks:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The webhook endpoint ID.
#### Response
200
application/json

Webhook endpoint secret reset.
A webhook endpoint.
external_id
string | null
required
An ID from your own system to reference this resource. It must be unique within the organization for this type of resource.
Example:
`"ext_1337"`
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
id
string\<uuid4\>
required
The ID of the object.
url
string
required
The URL where the webhook events will be sent.
Example:
`"https://webhook.site/cb791d80-f26e-4f8c-be88-6e56054192b0"`
api_version
string
required
The API version that'll be used in event payloads.
format
enum\<string\>
required
The format of the webhook payload.
Available options
:
`raw`
,
`discord`
,
`slack`
,
`mcp`
secret
string
required
The secret used to sign the webhook events.
Example:
`"whsec_ovyN6cPrTv56AApvzCaJno08SSmGJmgbWilb33N2JuK"`
organization_id
string\<uuid4\>
required
The organization ID associated with the webhook endpoint.
events
enum\<string\>\[\]
required
The events that will trigger the webhook.
Available options
:
`checkout.created`
,
`checkout.updated`
,
`checkout.expired`
,
`customer.created`
,
`customer.updated`
,
`customer.deleted`
,
`customer.state_changed`
,
`customer_seat.assigned`
,
`customer_seat.claimed`
,
`customer_seat.revoked`
,
`member.created`
,
`member.updated`
,
`member.deleted`
,
`order.created`
,
`order.updated`
,
`order.paid`
,
`order.refunded`
,
`subscription.created`
,
`subscription.updated`
,
`subscription.active`
,
`subscription.canceled`
,
`subscription.uncanceled`
,
`subscription.cycled`
,
`subscription.revoked`
,
`subscription.past_due`
,
`subscription.paused`
,
`subscription.resumed`
,
`subscription.migrated`
,
`refund.created`
,
`refund.updated`
,
`dispute.created`
,
`dispute.updated`
,
`product.created`
,
`product.updated`
,
`discount.created`
,
`discount.updated`
,
`discount.deleted`
,
`benefit.created`
,
`benefit.updated`
,
`benefit_grant.created`
,
`benefit_grant.cycled`
,
`benefit_grant.updated`
,
`benefit_grant.revoked`
,
`organization.updated`
enabled
boolean
required
Whether the webhook endpoint is enabled and will receive events.
uses_standard_webhook_signature
boolean
required
read-only
Whether Polar signs deliveries to this endpoint with Standard Webhooks. False means Polar's original HMAC over the UTF-8 bytes of the full secret.
name
string | null
An optional name for the webhook endpoint to help organize and identify it.
