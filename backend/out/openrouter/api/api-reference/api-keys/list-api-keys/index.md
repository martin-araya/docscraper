List API keys

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/keys \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/keys"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/keys', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/keys",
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

	url := "https://openrouter.ai/api/v1/keys"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/keys")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/keys")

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
      "byok_usage": 17.38,
      "byok_usage_daily": 17.38,
      "byok_usage_monthly": 17.38,
      "byok_usage_weekly": 17.38,
      "created_at": "2025-08-24T10:30:00Z",
      "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
      "disabled": false,
      "expires_at": "2027-12-31T23:59:59Z",
      "hash": "f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943",
      "include_byok_in_limit": false,
      "label": "Production API Key",
      "last_used_at": "2026-09-15T15:45:00Z",
      "limit": 100,
      "limit_remaining": 74.5,
      "limit_reset": "monthly",
      "name": "My Production Key",
      "updated_at": "2025-08-24T15:45:00Z",
      "usage": 25.5,
      "usage_daily": 25.5,
      "usage_monthly": 25.5,
      "usage_weekly": 25.5,
      "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
    }
  ]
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
    "code": 429,
    "message": "Rate limit exceeded"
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
keys
List API keys

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/keys \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/keys"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/keys', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/keys",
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

	url := "https://openrouter.ai/api/v1/keys"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/keys")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/keys")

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
      "byok_usage": 17.38,
      "byok_usage_daily": 17.38,
      "byok_usage_monthly": 17.38,
      "byok_usage_weekly": 17.38,
      "created_at": "2025-08-24T10:30:00Z",
      "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
      "disabled": false,
      "expires_at": "2027-12-31T23:59:59Z",
      "hash": "f01d52606dc8f0a8303a7b5cc3fa07109c2e346cec7c0a16b40de462992ce943",
      "include_byok_in_limit": false,
      "label": "Production API Key",
      "last_used_at": "2026-09-15T15:45:00Z",
      "limit": 100,
      "limit_remaining": 74.5,
      "limit_reset": "monthly",
      "name": "My Production Key",
      "updated_at": "2025-08-24T15:45:00Z",
      "usage": 25.5,
      "usage_daily": 25.5,
      "usage_monthly": 25.5,
      "usage_weekly": 25.5,
      "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
    }
  ]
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
    "code": 429,
    "message": "Rate limit exceeded"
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
[](#parameter-include-disabled)
include_disabled
string

Whether to include disabled API keys in the response
Example:
`"false"`
[](#parameter-include-expired)
include_expired
string
Whether to include expired API keys in the response. Expired keys are excluded by default and returned only when this is true.
Example:
`"false"`
[](#parameter-one-of-0)
offset
integer | null
Number of API keys to skip for pagination
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-workspace-id)
workspace_id
string\<uuid\>
Filter API keys by workspace ID. By default an organization-scoped management key gets the default workspace; a workspace-scoped management key always gets its own workspace and cannot list another.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
[](#parameter-tag)
tag
string
Only return API keys with this tag: `team` matches the tag key with any value, `team:billing` that exact value (case-insensitive).
Example:
`"team:billing"`
[](#parameter-creator-user-id)
creator_user_id
string
Only return API keys created by this user ID (the `creator_user_id` on each key). Requires a management key that can view key creators.
Required string length
: 
`` 1 - 255 ``
Example:
`"user_2dHFtVWx2n56w6HkM0000000000"`
#### Response

List of API keys
[](#response-data)
data
object\[\]
required
List of API keys
> **Show child attributes**
