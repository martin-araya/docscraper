Update an API key

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/keys/{hash} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "disabled": false,
  "include_byok_in_limit": true,
  "limit": 75,
  "limit_reset": "daily",
  "name": "Updated API Key Name"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/keys/{hash}"

payload = {
    "disabled": False,
    "include_byok_in_limit": True,
    "limit": 75,
    "limit_reset": "daily",
    "name": "Updated API Key Name"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.patch(url, json=payload, headers=headers)

print(response.text)
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    disabled: false,
    include_byok_in_limit: true,
    limit: 75,
    limit_reset: 'daily',
    name: 'Updated API Key Name'
  })
};

fetch('https://openrouter.ai/api/v1/keys/{hash}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/keys/{hash}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'disabled' => false,
    'include_byok_in_limit' => true,
    'limit' => 75,
    'limit_reset' => 'daily',
    'name' => 'Updated API Key Name'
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

	url := "https://openrouter.ai/api/v1/keys/{hash}"

	payload := strings.NewReader("{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/keys/{hash}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/keys/{hash}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "byok_usage": 17.38,
    "byok_usage_daily": 17.38,
    "byok_usage_monthly": 17.38,
    "byok_usage_weekly": 17.38,
    "created_at": "2025-08-24T10:30:00Z",
    "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
    "disabled": false,
    "expires_at": null,
    "hash": "f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943",
    "include_byok_in_limit": true,
    "label": "Updated API Key Name",
    "last_used_at": "2026-09-15T15:45:00Z",
    "limit": 75,
    "limit_remaining": 32.12,
    "limit_reset": "daily",
    "name": "Updated API Key Name",
    "updated_at": "2025-08-24T16:00:00Z",
    "usage": 25.5,
    "usage_daily": 25.5,
    "usage_monthly": 25.5,
    "usage_weekly": 25.5,
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
  }
}
```
PATCH
/
keys
/
{hash}
Update an API key

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/keys/{hash} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "disabled": false,
  "include_byok_in_limit": true,
  "limit": 75,
  "limit_reset": "daily",
  "name": "Updated API Key Name"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/keys/{hash}"

payload = {
    "disabled": False,
    "include_byok_in_limit": True,
    "limit": 75,
    "limit_reset": "daily",
    "name": "Updated API Key Name"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.patch(url, json=payload, headers=headers)

print(response.text)
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    disabled: false,
    include_byok_in_limit: true,
    limit: 75,
    limit_reset: 'daily',
    name: 'Updated API Key Name'
  })
};

fetch('https://openrouter.ai/api/v1/keys/{hash}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/keys/{hash}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'disabled' => false,
    'include_byok_in_limit' => true,
    'limit' => 75,
    'limit_reset' => 'daily',
    'name' => 'Updated API Key Name'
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

	url := "https://openrouter.ai/api/v1/keys/{hash}"

	payload := strings.NewReader("{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/keys/{hash}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/keys/{hash}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"disabled\": false,\n  \"include_byok_in_limit\": true,\n  \"limit\": 75,\n  \"limit_reset\": \"daily\",\n  \"name\": \"Updated API Key Name\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "byok_usage": 17.38,
    "byok_usage_daily": 17.38,
    "byok_usage_monthly": 17.38,
    "byok_usage_weekly": 17.38,
    "created_at": "2025-08-24T10:30:00Z",
    "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
    "disabled": false,
    "expires_at": null,
    "hash": "f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943",
    "include_byok_in_limit": true,
    "label": "Updated API Key Name",
    "last_used_at": "2026-09-15T15:45:00Z",
    "limit": 75,
    "limit_remaining": 32.12,
    "limit_reset": "daily",
    "name": "Updated API Key Name",
    "updated_at": "2025-08-24T16:00:00Z",
    "usage": 25.5,
    "usage_daily": 25.5,
    "usage_monthly": 25.5,
    "usage_weekly": 25.5,
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
  }
}
```

#### Authorizations
[](#authorization-authorization)
Authorization
string
header
required

API key as bearer token in Authorization header
#### Path Parameters
[](#parameter-hash)
hash
string
required

The hash identifier of the API key to update
Example:
`"f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943"`
#### Body
application/json
[](#body-disabled)
disabled
boolean

Whether to disable the API key
Example:
`false`
[](#body-include-byok-in-limit)
include_byok_in_limit
boolean
Whether external BYOK usage counts toward this key's limit. When false, only credit usage is checked against `limit`.
Example:
`true`
[](#body-limit-one-of-0)
limit
number\<double\> | null
New spending limit for the API key in USD
Required range
: 
`` x >= 0 ``
Example:
`75`
[](#body-limit-reset-one-of-0)
limit_reset
enum\<string\> | null
New limit reset type for the API key (daily, weekly, monthly, or null for no reset). Resets happen automatically at midnight UTC, and weeks are Monday through Sunday.
Available options
:
`daily`
,
`weekly`
,
`monthly`
,
`null`
Example:
`"daily"`
[](#body-name)
name
string
New name for the API key
Required string length
: 
`` 1 - 256 ``
Example:
`` "Updated API Key Name" ``
[](#body-tags)
tags
object\[\]
Replace the API key's tags with this set (at most 5). Send an empty array to remove all tags.
Maximum array length
: 
`5`
> **Show child attributes**
Example:

```json
[  { "key": "team", "value": "billing" },  { "key": "beta" }]
```
[](#body-workspace-id)
workspace_id
string\<uuid\>

Move the API key to this workspace. The key keeps its value; guardrail selections move with it, except direct guardrail assignments owned by the key's current workspace, which are removed along with the selections derived from them, while other workspace-scoped settings (presets, BYOK keys, broadcast destinations, routing rules) do not. Sending the key's current workspace is a no-op.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
#### Response

API key updated successfully
[](#response-data)
data
object
required
The updated API key information
> **Show child attributes**
Example:

```json
{  "byok_usage": 17.38,  "byok_usage_daily": 17.38,  "byok_usage_monthly": 17.38,  "byok_usage_weekly": 17.38,  "created_at": "2025-08-24T10:30:00Z",  "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",  "disabled": false,  "expires_at": "2027-12-31T23:59:59Z",  "external_user": null,  "hash": "f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943",  "include_byok_in_limit": false,  "label": "sk-or-v1-0e6...1c96",  "last_used_at": "2026-09-15T15:45:00Z",  "limit": 100,  "limit_remaining": 74.5,  "limit_reset": "monthly",  "name": "My Production Key",  "updated_at": "2025-08-24T15:45:00Z",  "usage": 25.5,  "usage_daily": 25.5,  "usage_monthly": 25.5,  "usage_weekly": 25.5,  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"}
```
