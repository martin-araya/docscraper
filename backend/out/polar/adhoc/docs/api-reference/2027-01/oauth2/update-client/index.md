---
title: Update Client - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/oauth2/update-client
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:56.668923Z'
content_hash: c91ddf4fbe67ad025799e00f802513a714e6cd0b334b15072c4528e14d4c5e9e
breadcrumbs: []
parent: null
order: 819
license: null
---

OAuth 2.0

# Update Client <a id="page-title"></a>

Update an OAuth2 client.
PUT
/
v1
/
oauth2
/
register
/
{client_id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.oauth2.clients.oauth2.update_client(
    'string',
    redirect_uris=['https://example.com'],
    token_endpoint_auth_method='client_secret_post',
    grant_types=['authorization_code', 'refresh_token'],
    response_types=['code'],
    scope=('openid profile email user:read user:write organizations:read '
     'organizations:write custom_fields:read custom_fields:write '
     'discounts:read discounts:write checkout_links:read '
     'checkout_links:write checkouts:read checkouts:write '
     'transactions:read transactions:write payouts:read payouts:write '
     'products:read products:write benefits:read benefits:write '
     'catalogs:read events:read events:write meters:read meters:write '
     'files:read files:write subscriptions:read subscriptions:write '
     'customers:read customers:write members:read members:write '
     'wallets:read wallets:write disputes:read disputes:write '
     'customer_meters:read customer_sessions:write member_sessions:write '
     'customer_seats:read customer_seats:write orders:read orders:write '
     'refunds:read refunds:write payments:read metrics:read metrics:write '
     'webhooks:read webhooks:write license_keys:read license_keys:write '
     'customer_portal:read customer_portal:write notifications:read '
     'notifications:write notification_recipients:read '
     'notification_recipients:write'),
    client_name='string',
    client_id='string',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.oauth2.clients.oauth2.updateClient(
  "string",
  {
    "redirect_uris": [
      "https://example.com"
    ],
    "token_endpoint_auth_method": "client_secret_post",
    "grant_types": [
      "authorization_code",
      "refresh_token"
    ],
    "response_types": [
      "code"
    ],
    "scope": "openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write",
    "client_name": "string",
    "client_id": "string"
  },
);
console.log(response);
```

```bash
curl --request PUT \
  --url https://api.polar.sh/v1/oauth2/register/{client_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "redirect_uris": [
    "<string>"
  ],
  "client_name": "<string>",
  "client_id": "<string>",
  "token_endpoint_auth_method": "client_secret_post",
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "scope": "openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write",
  "client_uri": "<string>",
  "logo_uri": "<string>",
  "tos_uri": "<string>",
  "policy_uri": "<string>",
  "default_sub_type": "user"
}
'
```

```javascript
const options = {
  method: 'PUT',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    redirect_uris: ['<string>'],
    client_name: '<string>',
    client_id: '<string>',
    token_endpoint_auth_method: 'client_secret_post',
    grant_types: ['authorization_code', 'refresh_token'],
    response_types: ['code'],
    scope: 'openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write',
    client_uri: '<string>',
    logo_uri: '<string>',
    tos_uri: '<string>',
    policy_uri: '<string>',
    default_sub_type: 'user'
  })
};

fetch('https://api.polar.sh/v1/oauth2/register/{client_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/oauth2/register/{client_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'redirect_uris' => [
        '<string>'
    ],
    'client_name' => '<string>',
    'client_id' => '<string>',
    'token_endpoint_auth_method' => 'client_secret_post',
    'grant_types' => [
        'authorization_code',
        'refresh_token'
    ],
    'response_types' => [
        'code'
    ],
    'scope' => 'openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write',
    'client_uri' => '<string>',
    'logo_uri' => '<string>',
    'tos_uri' => '<string>',
    'policy_uri' => '<string>',
    'default_sub_type' => 'user'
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

	url := "https://api.polar.sh/v1/oauth2/register/{client_id}"

	payload := strings.NewReader("{\n  \"redirect_uris\": [\n    \"<string>\"\n  ],\n  \"client_name\": \"<string>\",\n  \"client_id\": \"<string>\",\n  \"token_endpoint_auth_method\": \"client_secret_post\",\n  \"grant_types\": [\n    \"authorization_code\",\n    \"refresh_token\"\n  ],\n  \"response_types\": [\n    \"code\"\n  ],\n  \"scope\": \"openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write\",\n  \"client_uri\": \"<string>\",\n  \"logo_uri\": \"<string>\",\n  \"tos_uri\": \"<string>\",\n  \"policy_uri\": \"<string>\",\n  \"default_sub_type\": \"user\"\n}")

	req, _ := http.NewRequest("PUT", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.put("https://api.polar.sh/v1/oauth2/register/{client_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"redirect_uris\": [\n    \"<string>\"\n  ],\n  \"client_name\": \"<string>\",\n  \"client_id\": \"<string>\",\n  \"token_endpoint_auth_method\": \"client_secret_post\",\n  \"grant_types\": [\n    \"authorization_code\",\n    \"refresh_token\"\n  ],\n  \"response_types\": [\n    \"code\"\n  ],\n  \"scope\": \"openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write\",\n  \"client_uri\": \"<string>\",\n  \"logo_uri\": \"<string>\",\n  \"tos_uri\": \"<string>\",\n  \"policy_uri\": \"<string>\",\n  \"default_sub_type\": \"user\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/oauth2/register/{client_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"redirect_uris\": [\n    \"<string>\"\n  ],\n  \"client_name\": \"<string>\",\n  \"client_id\": \"<string>\",\n  \"token_endpoint_auth_method\": \"client_secret_post\",\n  \"grant_types\": [\n    \"authorization_code\",\n    \"refresh_token\"\n  ],\n  \"response_types\": [\n    \"code\"\n  ],\n  \"scope\": \"openid profile email user:read user:write organizations:read organizations:write custom_fields:read custom_fields:write discounts:read discounts:write checkout_links:read checkout_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer_meters:read customer_sessions:write member_sessions:write customer_seats:read customer_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license_keys:read license_keys:write customer_portal:read customer_portal:write notifications:read notifications:write notification_recipients:read notification_recipients:write\",\n  \"client_uri\": \"<string>\",\n  \"logo_uri\": \"<string>\",\n  \"tos_uri\": \"<string>\",\n  \"policy_uri\": \"<string>\",\n  \"default_sub_type\": \"user\"\n}"

response = http.request(request)
puts response.read_body
```
422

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
Authorization
string
header
required

You can generate a Personal Access Token from your [settings](https://polar.sh/settings).
#### Path Parameters
client_id
string
required

#### Body
application/json
redirect_uris
string\<uri\>\[\]
required
Minimum string length
: 
`1`
client_name
string
required
client_id
string
required
token_endpoint_auth_method
enum\<string\>
default:
client\_secret\_post
Available options
:
`client_secret_basic`
,
`client_secret_post`
,
`none`
grant_types
enum\<string\>\[\]
Available options
:
`authorization_code`
,
`refresh_token`
response_types
string\[\]
Allowed value: 
`"code"`
id_token_signed_response_alg
enum\<string\>

Signing algorithm for ID tokens. Defaults to RS256.
Available options
:
`RS256`
,
`ES256`
scope
string
default:
openid profile email user:read user:write organizations:read organizations:write custom\_fields:read custom\_fields:write discounts:read discounts:write checkout\_links:read checkout\_links:write checkouts:read checkouts:write transactions:read transactions:write payouts:read payouts:write products:read products:write benefits:read benefits:write catalogs:read events:read events:write meters:read meters:write files:read files:write subscriptions:read subscriptions:write customers:read customers:write members:read members:write wallets:read wallets:write disputes:read disputes:write customer\_meters:read customer\_sessions:write member\_sessions:write customer\_seats:read customer\_seats:write orders:read orders:write refunds:read refunds:write payments:read metrics:read metrics:write webhooks:read webhooks:write license\_keys:read license\_keys:write customer\_portal:read customer\_portal:write notifications:read notifications:write notification\_recipients:read notification\_recipients:write
client_uri
string | null
logo_uri
string\<uri\> | null
Required string length
: 
`1 - 2083`
tos_uri
string\<uri\> | null
Required string length
: 
`1 - 2083`
policy_uri
string\<uri\> | null
Required string length
: 
`1 - 2083`
default_sub_type
enum\<string\>
default:
user
Available options
:
`user`
,
`organization`
#### Response
200
application/json

Successful Response
