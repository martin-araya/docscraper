Get current API key

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/key \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/key"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/key', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/key",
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

	url := "https://openrouter.ai/api/v1/key"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/key")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/key")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "allowed_data_regions": [
      "global",
      "europe",
      "us"
    ],
    "budgets": [
      {
        "budget_id": null,
        "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
        "include_byok": false,
        "limit_usd": 50,
        "remaining_usd": 17.5,
        "reset_interval": "weekly",
        "resets_at": "2026-10-12T00:00:00.000Z",
        "scope": "member",
        "spend_usd": 32.5
      }
    ],
    "byok_usage": 17.38,
    "byok_usage_daily": 17.38,
    "byok_usage_monthly": 17.38,
    "byok_usage_weekly": 17.38,
    "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
    "effective_budget": {
      "budget_id": null,
      "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
      "include_byok": false,
      "limit_usd": 50,
      "remaining_usd": 17.5,
      "reset_interval": "weekly",
      "resets_at": "2026-10-12T00:00:00.000Z",
      "scope": "member",
      "spend_usd": 32.5
    },
    "expires_at": "2027-12-31T23:59:59Z",
    "free_model_daily_requests": {
      "limit": 50,
      "remaining": 38,
      "used": 12
    },
    "include_byok_in_limit": false,
    "is_free_tier": false,
    "is_management_key": false,
    "is_provisioning_key": false,
    "label": "sk-or-v1-au7...890",
    "limit": 100,
    "limit_remaining": 74.5,
    "limit_reset": "monthly",
    "organization_id": null,
    "rate_limit": {
      "interval": "1h",
      "note": "This field is deprecated and safe to ignore.",
      "requests": 1000
    },
    "usage": 25.5,
    "usage_daily": 25.5,
    "usage_monthly": 25.5,
    "usage_weekly": 25.5,
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
key
Get current API key

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/key \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/key"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/key', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/key",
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

	url := "https://openrouter.ai/api/v1/key"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/key")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/key")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "allowed_data_regions": [
      "global",
      "europe",
      "us"
    ],
    "budgets": [
      {
        "budget_id": null,
        "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
        "include_byok": false,
        "limit_usd": 50,
        "remaining_usd": 17.5,
        "reset_interval": "weekly",
        "resets_at": "2026-10-12T00:00:00.000Z",
        "scope": "member",
        "spend_usd": 32.5
      }
    ],
    "byok_usage": 17.38,
    "byok_usage_daily": 17.38,
    "byok_usage_monthly": 17.38,
    "byok_usage_weekly": 17.38,
    "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",
    "effective_budget": {
      "budget_id": null,
      "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
      "include_byok": false,
      "limit_usd": 50,
      "remaining_usd": 17.5,
      "reset_interval": "weekly",
      "resets_at": "2026-10-12T00:00:00.000Z",
      "scope": "member",
      "spend_usd": 32.5
    },
    "expires_at": "2027-12-31T23:59:59Z",
    "free_model_daily_requests": {
      "limit": 50,
      "remaining": 38,
      "used": 12
    },
    "include_byok_in_limit": false,
    "is_free_tier": false,
    "is_management_key": false,
    "is_provisioning_key": false,
    "label": "sk-or-v1-au7...890",
    "limit": 100,
    "limit_remaining": 74.5,
    "limit_reset": "monthly",
    "organization_id": null,
    "rate_limit": {
      "interval": "1h",
      "note": "This field is deprecated and safe to ignore.",
      "requests": 1000
    },
    "usage": 25.5,
    "usage_daily": 25.5,
    "usage_monthly": 25.5,
    "usage_weekly": 25.5,
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
#### Response

API key details
[](#response-data)
data
object
required
Current API key information
> **Show child attributes**
Example:

```json
{  "allowed_data_regions": ["global", "europe", "us"],  "budgets": [    {      "budget_id": null,      "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",      "include_byok": false,      "limit_usd": 50,      "remaining_usd": 17.5,      "reset_interval": "weekly",      "resets_at": "2026-10-12T00:00:00.000Z",      "scope": "member",      "spend_usd": 32.5    }  ],  "byok_usage": 17.38,  "byok_usage_daily": 17.38,  "byok_usage_monthly": 17.38,  "byok_usage_weekly": 17.38,  "creator_user_id": "user_2dHFtVWx2n56w6HkM0000000000",  "effective_budget": {    "budget_id": null,    "guardrail_id": "0df9e665-d932-5740-b2c7-b52af166bc11",    "include_byok": false,    "limit_usd": 50,    "remaining_usd": 17.5,    "reset_interval": "weekly",    "resets_at": "2026-10-12T00:00:00.000Z",    "scope": "member",    "spend_usd": 32.5  },  "expires_at": "2027-12-31T23:59:59Z",  "free_model_daily_requests": { "limit": 50, "remaining": 38, "used": 12 },  "include_byok_in_limit": false,  "is_free_tier": false,  "is_management_key": false,  "is_provisioning_key": false,  "label": "sk-or-v1-au7...890",  "limit": 100,  "limit_remaining": 74.5,  "limit_reset": "monthly",  "rate_limit": {    "interval": "1h",    "note": "This field is deprecated and safe to ignore.",    "requests": 1000  },  "usage": 25.5,  "usage_daily": 25.5,  "usage_monthly": 25.5,  "usage_weekly": 25.5}
```
