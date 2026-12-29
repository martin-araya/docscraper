Update an observability destination

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/observability/destinations/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "enabled": false,
  "name": "Updated Langfuse"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/observability/destinations/{id}"

payload = {
    "enabled": False,
    "name": "Updated Langfuse"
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
  body: JSON.stringify({enabled: false, name: 'Updated Langfuse'})
};

fetch('https://openrouter.ai/api/v1/observability/destinations/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/observability/destinations/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'enabled' => false,
    'name' => 'Updated Langfuse'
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

	url := "https://openrouter.ai/api/v1/observability/destinations/{id}"

	payload := strings.NewReader("{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/observability/destinations/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/observability/destinations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "api_key_hashes": null,
    "broadcast_generation_cost": false,
    "broadcast_generation_cost_allocation": false,
    "broadcast_generation_identity": false,
    "broadcast_generation_request_context": false,
    "config": {
      "baseUrl": "https://us.cloud.langfuse.com",
      "publicKey": "pk-l...EfGh",
      "secretKey": "sk-l...AbCd"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "enabled": true,
    "filter_rules": null,
    "id": "99999999-aaaa-bbbb-cccc-dddddddddddd",
    "name": "Production Langfuse",
    "privacy_mode": false,
    "regions": [
      "global"
    ],
    "sampling_rate": 1,
    "type": "langfuse",
    "updated_at": "2025-08-24T15:45:00Z",
    "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
  }
}
```

```json
{
  "error": {
    "code": 400,
    "message": "Invalid request parameters"
  }
}
```

```json
{
  "error": {
    "code": 401,
    "message": "Missing Authentication header"
  }
}
```

```json
{
  "error": {
    "code": 403,
    "message": "Only management keys can perform this operation"
  }
}
```

```json
{
  "error": {
    "code": 404,
    "message": "Resource not found"
  }
}
```

```json
{
  "error": {
    "code": 409,
    "message": "Resource conflict. Please try again later."
  }
}
```

```json
{
  "error": {
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
PATCH
/
observability
/
destinations
/
{id}
Update an observability destination

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/observability/destinations/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "enabled": false,
  "name": "Updated Langfuse"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/observability/destinations/{id}"

payload = {
    "enabled": False,
    "name": "Updated Langfuse"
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
  body: JSON.stringify({enabled: false, name: 'Updated Langfuse'})
};

fetch('https://openrouter.ai/api/v1/observability/destinations/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/observability/destinations/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'enabled' => false,
    'name' => 'Updated Langfuse'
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

	url := "https://openrouter.ai/api/v1/observability/destinations/{id}"

	payload := strings.NewReader("{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/observability/destinations/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/observability/destinations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"enabled\": false,\n  \"name\": \"Updated Langfuse\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "api_key_hashes": null,
    "broadcast_generation_cost": false,
    "broadcast_generation_cost_allocation": false,
    "broadcast_generation_identity": false,
    "broadcast_generation_request_context": false,
    "config": {
      "baseUrl": "https://us.cloud.langfuse.com",
      "publicKey": "pk-l...EfGh",
      "secretKey": "sk-l...AbCd"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "enabled": true,
    "filter_rules": null,
    "id": "99999999-aaaa-bbbb-cccc-dddddddddddd",
    "name": "Production Langfuse",
    "privacy_mode": false,
    "regions": [
      "global"
    ],
    "sampling_rate": 1,
    "type": "langfuse",
    "updated_at": "2025-08-24T15:45:00Z",
    "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
  }
}
```

```json
{
  "error": {
    "code": 400,
    "message": "Invalid request parameters"
  }
}
```

```json
{
  "error": {
    "code": 401,
    "message": "Missing Authentication header"
  }
}
```

```json
{
  "error": {
    "code": 403,
    "message": "Only management keys can perform this operation"
  }
}
```

```json
{
  "error": {
    "code": 404,
    "message": "Resource not found"
  }
}
```

```json
{
  "error": {
    "code": 409,
    "message": "Resource conflict. Please try again later."
  }
}
```

```json
{
  "error": {
    "code": 500,
    "message": "Internal Server Error"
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
[](#parameter-id)
id
string\<uuid\>
required

The destination ID (UUID).
Example:
`"99999999-aaaa-bbbb-cccc-dddddddddddd"`
#### Body
application/json
[](#body-api-key-hashes-one-of-0)
api_key_hashes
string\[\] | null

Optional allowlist of OpenRouter API key hashes. `null` clears the filter (all keys). Omitting leaves the current value. Must contain at least one hash if provided. Every hash must belong to an API key in the destination's workspace; any other hash returns 400. A hash the destination already lists is kept even if that key has since moved to another workspace, so an already-listed hash can always be written back.
Minimum array length
: 
`1`
Example:
`null`
[](#body-broadcast-generation-cost)
broadcast_generation_cost
boolean
Whether to include cost and billing generation metadata.
Example:
`false`
[](#body-broadcast-generation-cost-allocation)
broadcast_generation_cost_allocation
boolean
Beta. When true, include openrouter\_cost\_allocation: per-token-kind usage and cost, sent only when they reconcile with the billed cost.
Example:
`false`
[](#body-broadcast-generation-identity)
broadcast_generation_identity
boolean
Whether to include identity generation metadata.
Example:
`false`
[](#body-broadcast-generation-request-context)
broadcast_generation_request_context
boolean
Whether to include request-context generation metadata.
Example:
`false`
[](#body-config)
config
object
Provider-specific configuration fields to update. Masked values are ignored; unset fields keep their current value.
> **Show child attributes**
Example:

```json
{  "baseUrl": "https://us.cloud.langfuse.com",  "publicKey": "pk-l...EfGh",  "secretKey": "sk-l...AbCd"}
```
[](#body-enabled)
enabled
boolean

Whether the destination is enabled.
Example:
`true`
[](#body-filter-rules-one-of-0)
filter_rules
object | null
Optional structured filter rules. `null` clears the rules. Omitting keeps the current value.
> **Show child attributes**
Example:

`null`
[](#body-name)
name
string
Human-readable name for the destination.
Example:
`` "Production Langfuse" ``
[](#body-privacy-mode)
privacy_mode
boolean
When true, request/response bodies are not forwarded — only metadata.
Example:
`false`
[](#body-regions)
regions
enum\<string\>\[\]
Data regions this destination applies to. `eu` is accepted as an alias for `europe` and normalizes to `europe`. Omitting this field keeps the current value; it cannot be cleared.
Minimum array length
: 
`1`
`eu` is accepted as an alias for `europe` and normalizes to `europe`.
Available options
:
`global`
,
`europe`
,
`us`
,
`eu`
Example:
```json
["global"]
```
[](#body-sampling-rate)
sampling_rate
number\<double\>

Sampling rate between 0.0001 and 1 (1 = 100%).
Example:
`1`
#### Response

Destination updated successfully
[](#response-data)
data
object
required
The updated observability destination.
> **Show child attributes**
Example:

```json
{  "api_key_hashes": null,  "broadcast_generation_cost": false,  "broadcast_generation_cost_allocation": false,  "broadcast_generation_identity": false,  "broadcast_generation_request_context": false,  "config": {    "baseUrl": "https://us.cloud.langfuse.com",    "publicKey": "pk-l...EfGh",    "secretKey": "sk-l...AbCd"  },  "created_at": "2025-08-24T10:30:00Z",  "enabled": true,  "filter_rules": null,  "id": "99999999-aaaa-bbbb-cccc-dddddddddddd",  "name": "Production Langfuse",  "privacy_mode": false,  "regions": ["global"],  "sampling_rate": 1,  "type": "langfuse",  "updated_at": "2025-08-24T15:45:00Z",  "workspace_id": "550e8400-e29b-41d4-a716-446655440000"}
```
