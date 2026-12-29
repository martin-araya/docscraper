Create a guardrail

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/guardrails \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "allowed_data_regions": [
    "europe"
  ],
  "allowed_models": null,
  "allowed_providers": [
    "openai",
    "anthropic",
    "deepseek"
  ],
  "description": "A guardrail for limiting API usage",
  "enforce_zdr_anthropic": true,
  "enforce_zdr_google": false,
  "enforce_zdr_openai": true,
  "enforce_zdr_other": false,
  "enforce_zdr_xai": false,
  "ignored_models": null,
  "ignored_providers": null,
  "limit_usd": 50,
  "name": "My New Guardrail",
  "reset_interval": "monthly"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails"

payload = {
    "allowed_data_regions": ["europe"],
    "allowed_models": None,
    "allowed_providers": ["openai", "anthropic", "deepseek"],
    "description": "A guardrail for limiting API usage",
    "enforce_zdr_anthropic": True,
    "enforce_zdr_google": False,
    "enforce_zdr_openai": True,
    "enforce_zdr_other": False,
    "enforce_zdr_xai": False,
    "ignored_models": None,
    "ignored_providers": None,
    "limit_usd": 50,
    "name": "My New Guardrail",
    "reset_interval": "monthly"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.text)
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    allowed_data_regions: ['europe'],
    allowed_models: null,
    allowed_providers: ['openai', 'anthropic', 'deepseek'],
    description: 'A guardrail for limiting API usage',
    enforce_zdr_anthropic: true,
    enforce_zdr_google: false,
    enforce_zdr_openai: true,
    enforce_zdr_other: false,
    enforce_zdr_xai: false,
    ignored_models: null,
    ignored_providers: null,
    limit_usd: 50,
    name: 'My New Guardrail',
    reset_interval: 'monthly'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'allowed_data_regions' => [
        'europe'
    ],
    'allowed_models' => null,
    'allowed_providers' => [
        'openai',
        'anthropic',
        'deepseek'
    ],
    'description' => 'A guardrail for limiting API usage',
    'enforce_zdr_anthropic' => true,
    'enforce_zdr_google' => false,
    'enforce_zdr_openai' => true,
    'enforce_zdr_other' => false,
    'enforce_zdr_xai' => false,
    'ignored_models' => null,
    'ignored_providers' => null,
    'limit_usd' => 50,
    'name' => 'My New Guardrail',
    'reset_interval' => 'monthly'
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

	url := "https://openrouter.ai/api/v1/guardrails"

	payload := strings.NewReader("{\n  \"allowed_data_regions\": [\n    \"europe\"\n  ],\n  \"allowed_models\": null,\n  \"allowed_providers\": [\n    \"openai\",\n    \"anthropic\",\n    \"deepseek\"\n  ],\n  \"description\": \"A guardrail for limiting API usage\",\n  \"enforce_zdr_anthropic\": true,\n  \"enforce_zdr_google\": false,\n  \"enforce_zdr_openai\": true,\n  \"enforce_zdr_other\": false,\n  \"enforce_zdr_xai\": false,\n  \"ignored_models\": null,\n  \"ignored_providers\": null,\n  \"limit_usd\": 50,\n  \"name\": \"My New Guardrail\",\n  \"reset_interval\": \"monthly\"\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/guardrails")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"allowed_data_regions\": [\n    \"europe\"\n  ],\n  \"allowed_models\": null,\n  \"allowed_providers\": [\n    \"openai\",\n    \"anthropic\",\n    \"deepseek\"\n  ],\n  \"description\": \"A guardrail for limiting API usage\",\n  \"enforce_zdr_anthropic\": true,\n  \"enforce_zdr_google\": false,\n  \"enforce_zdr_openai\": true,\n  \"enforce_zdr_other\": false,\n  \"enforce_zdr_xai\": false,\n  \"ignored_models\": null,\n  \"ignored_providers\": null,\n  \"limit_usd\": 50,\n  \"name\": \"My New Guardrail\",\n  \"reset_interval\": \"monthly\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"allowed_data_regions\": [\n    \"europe\"\n  ],\n  \"allowed_models\": null,\n  \"allowed_providers\": [\n    \"openai\",\n    \"anthropic\",\n    \"deepseek\"\n  ],\n  \"description\": \"A guardrail for limiting API usage\",\n  \"enforce_zdr_anthropic\": true,\n  \"enforce_zdr_google\": false,\n  \"enforce_zdr_openai\": true,\n  \"enforce_zdr_other\": false,\n  \"enforce_zdr_xai\": false,\n  \"ignored_models\": null,\n  \"ignored_providers\": null,\n  \"limit_usd\": 50,\n  \"name\": \"My New Guardrail\",\n  \"reset_interval\": \"monthly\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "allowed_models": null,
    "allowed_providers": [
      "openai",
      "anthropic",
      "google"
    ],
    "created_at": "2025-08-24T10:30:00Z",
    "description": "A guardrail for limiting API usage",
    "enforce_zdr": null,
    "enforce_zdr_anthropic": true,
    "enforce_zdr_google": false,
    "enforce_zdr_openai": true,
    "enforce_zdr_other": false,
    "enforce_zdr_xai": false,
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "ignored_models": null,
    "ignored_providers": null,
    "include_byok_in_budgets": false,
    "limit_usd": 50,
    "name": "My New Guardrail",
    "reset_interval": "monthly",
    "updated_at": null,
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
