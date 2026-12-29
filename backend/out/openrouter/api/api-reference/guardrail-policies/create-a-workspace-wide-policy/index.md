Create a workspace-wide policy

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/guardrails/policies/account \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "include_byok_in_budgets": false,
    "limit_usd": 200,
    "reset_interval": "monthly"
  },
  "name": "Engineering monthly budget",
  "policy_type": "budget",
  "workspace_ids": [
    "0df9e665-d932-5740-b2c7-b52af166bc11"
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/account"

payload = {
    "config": {
        "include_byok_in_budgets": False,
        "limit_usd": 200,
        "reset_interval": "monthly"
    },
    "name": "Engineering monthly budget",
    "policy_type": "budget",
    "workspace_ids": ["0df9e665-d932-5740-b2c7-b52af166bc11"]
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
    config: {include_byok_in_budgets: false, limit_usd: 200, reset_interval: 'monthly'},
    name: 'Engineering monthly budget',
    policy_type: 'budget',
    workspace_ids: ['0df9e665-d932-5740-b2c7-b52af166bc11']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/account', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/account",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'include_byok_in_budgets' => false,
        'limit_usd' => 200,
        'reset_interval' => 'monthly'
    ],
    'name' => 'Engineering monthly budget',
    'policy_type' => 'budget',
    'workspace_ids' => [
        '0df9e665-d932-5740-b2c7-b52af166bc11'
    ]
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/account"

	payload := strings.NewReader("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/guardrails/policies/account")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/account")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "include_byok_in_budgets": false,
      "limit_usd": 200,
      "reset_interval": "monthly"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "is_default": true,
    "is_synced": true,
    "is_workspace_default_synced": true,
    "name": "Engineering monthly budget",
    "opted_out_workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ],
    "policy_type": "budget",
    "updated_at": "<string>",
    "workspace_count": 1,
    "workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ]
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
