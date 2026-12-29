Create a model availability policy

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/guardrails/policies/model-availability \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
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
  "name": "Engineering monthly budget",
  "policy_type": "model_availability",
  "api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "is_workspace_default": true,
  "member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "move_existing_assignments": true,
  "opted_out_api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "opted_out_member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

payload = {
    "config": {
        "allowed_models": ["openai/gpt-4o", "anthropic/claude-sonnet-4"],
        "allowed_providers": ["openai", "anthropic"],
        "enforce_zdr_anthropic": True,
        "enforce_zdr_openai": True
    },
    "name": "Engineering monthly budget",
    "policy_type": "model_availability",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "move_existing_assignments": True,
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
    config: {
      allowed_models: ['openai/gpt-4o', 'anthropic/claude-sonnet-4'],
      allowed_providers: ['openai', 'anthropic'],
      enforce_zdr_anthropic: true,
      enforce_zdr_openai: true
    },
    name: 'Engineering monthly budget',
    policy_type: 'model_availability',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    move_existing_assignments: true,
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11'
  })
};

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
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'allowed_models' => [
                'openai/gpt-4o',
                'anthropic/claude-sonnet-4'
        ],
        'allowed_providers' => [
                'openai',
                'anthropic'
        ],
        'enforce_zdr_anthropic' => true,
        'enforce_zdr_openai' => true
    ],
    'name' => 'Engineering monthly budget',
    'policy_type' => 'model_availability',
    'api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'is_workspace_default' => true,
    'member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'move_existing_assignments' => true,
    'opted_out_api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'opted_out_member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11'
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/model-availability"

	payload := strings.NewReader("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"model_availability\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/guardrails/policies/model-availability")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"model_availability\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/model-availability")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"model_availability\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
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
    "name": "Engineering monthly budget",
    "policy_type": "model_availability"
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
