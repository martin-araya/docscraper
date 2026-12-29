Create a capacity policy

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/guardrails/policies/capacity \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "bucket_by": [
      "member",
      "model"
    ],
    "limits": [
      {
        "limit": 100000,
        "models": "all",
        "unit": "tokens"
      }
    ]
  },
  "name": "Engineering monthly budget",
  "policy_type": "rate_limit",
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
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
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/capacity"

payload = {
    "config": {
        "bucket_by": ["member", "model"],
        "limits": [
            {
                "limit": 100000,
                "models": "all",
                "unit": "tokens"
            }
        ]
    },
    "name": "Engineering monthly budget",
    "policy_type": "rate_limit",
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "move_existing_assignments": True,
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"]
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
      bucket_by: ['member', 'model'],
      limits: [{limit: 100000, models: 'all', unit: 'tokens'}]
    },
    name: 'Engineering monthly budget',
    policy_type: 'rate_limit',
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    move_existing_assignments: true,
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/capacity', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/capacity",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'bucket_by' => [
                'member',
                'model'
        ],
        'limits' => [
                [
                                'limit' => 100000,
                                'models' => 'all',
                                'unit' => 'tokens'
                ]
        ]
    ],
    'name' => 'Engineering monthly budget',
    'policy_type' => 'rate_limit',
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11',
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/capacity"

	payload := strings.NewReader("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"rate_limit\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/guardrails/policies/capacity")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"rate_limit\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/capacity")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"rate_limit\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"move_existing_assignments\": true,\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "bucket_by": [
        "member",
        "model"
      ],
      "limits": [
        {
          "limit": 100000,
          "models": "all",
          "unit": "tokens"
        }
      ]
    },
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Engineering monthly budget",
    "policy_type": "rate_limit"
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
    "message": "Capacity policies are only available to Enterprise customers in the private beta."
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
