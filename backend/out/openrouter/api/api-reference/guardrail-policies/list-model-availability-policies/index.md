List model availability policies

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/guardrails/policies/model-availability \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/guardrails/policies/model-availability', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/model-availability",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/guardrails/policies/model-availability")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/model-availability")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [
    {
      "api_key_count": 1,
      "config": {
        "allowed_models": [
          "openai/gpt-4o",
          "anthropic/claude-sonnet-4"
        ],
        "allowed_providers": [
          "openai",
          "anthropic"
        ],
        "enforce_zdr_anthropic": true,
        "enforce_zdr_openai": true
      },
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "member_count": 1,
      "name": "Engineering monthly budget",
      "policy_type": "model_availability",
      "updated_at": "<string>",
      "is_legacy_mapped": true,
      "is_workspace_default": true,
      "legacy_guardrail_ids": [
        "<string>"
      ],
      "replaced_legacy_guardrail_ids": [
        "<string>"
      ]
    }
  ],
  "total_count": 1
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
guardrails
/
policies
/
model-availability
List model availability policies

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/guardrails/policies/model-availability \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/guardrails/policies/model-availability', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/model-availability",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/guardrails/policies/model-availability")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/model-availability")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [
    {
      "api_key_count": 1,
      "config": {
        "allowed_models": [
          "openai/gpt-4o",
          "anthropic/claude-sonnet-4"
        ],
        "allowed_providers": [
          "openai",
          "anthropic"
        ],
        "enforce_zdr_anthropic": true,
        "enforce_zdr_openai": true
      },
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "member_count": 1,
      "name": "Engineering monthly budget",
      "policy_type": "model_availability",
      "updated_at": "<string>",
      "is_legacy_mapped": true,
      "is_workspace_default": true,
      "legacy_guardrail_ids": [
        "<string>"
      ],
      "replaced_legacy_guardrail_ids": [
        "<string>"
      ]
    }
  ],
  "total_count": 1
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
#### Query Parameters
[](#parameter-offset)
offset
integer

Number of records to skip for pagination. When both offset and limit are omitted, the full list is returned
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-limit)
limit
integer
Maximum number of records to return (max 100). When both offset and limit are omitted, the full list is returned
Required range
: 
`` 1 <= x <= 100 ``
Example:
`50`
[](#parameter-workspace-id)
workspace_id
string\<uuid\>
Workspace the policy belongs to. Required for an organization management key; a workspace-scoped key defaults to its own workspace and gets 403 for any other.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
#### Response

List of model availability policies
[](#response-data)
data
object\[\]
required
> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of policies
Required range
: 
`` x >= 0 ``
Example:
`1`
