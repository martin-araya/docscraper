Create a private endpoint

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/private-endpoints \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "model_permaslug": "openai/gpt-4o-2024-08-06",
  "provider_slug": "azure",
  "upstream_model_id": "gpt-4o-prod",
  "activate": {
    "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
  },
  "base_url": "https://contoso.openai.azure.com",
  "declared_parameters": [
    "temperature",
    "seed"
  ],
  "declared_region": "us",
  "declared_zdr": true,
  "pricing": {
    "cache_read": "0.00000025",
    "cache_write": "0.000003125",
    "completion": "0.00001",
    "prompt": "0.0000025"
  },
  "settings": {
    "context_length": 128000,
    "reasoning": {
      "supported": true
    }
  }
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-endpoints"

payload = {
    "model_permaslug": "openai/gpt-4o-2024-08-06",
    "provider_slug": "azure",
    "upstream_model_id": "gpt-4o-prod",
    "activate": { "workspace_id": "550e8400-e29b-41d4-a716-446655440000" },
    "base_url": "https://contoso.openai.azure.com",
    "declared_parameters": ["temperature", "seed"],
    "declared_region": "us",
    "declared_zdr": True,
    "pricing": {
        "cache_read": "0.00000025",
        "cache_write": "0.000003125",
        "completion": "0.00001",
        "prompt": "0.0000025"
    },
    "settings": {
        "context_length": 128000,
        "reasoning": { "supported": True }
    }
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
    model_permaslug: 'openai/gpt-4o-2024-08-06',
    provider_slug: 'azure',
    upstream_model_id: 'gpt-4o-prod',
    activate: {workspace_id: '550e8400-e29b-41d4-a716-446655440000'},
    base_url: 'https://contoso.openai.azure.com',
    declared_parameters: ['temperature', 'seed'],
    declared_region: 'us',
    declared_zdr: true,
    pricing: {
      cache_read: '0.00000025',
      cache_write: '0.000003125',
      completion: '0.00001',
      prompt: '0.0000025'
    },
    settings: {context_length: 128000, reasoning: {supported: true}}
  })
};

fetch('https://openrouter.ai/api/v1/private-endpoints', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/private-endpoints",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'model_permaslug' => 'openai/gpt-4o-2024-08-06',
    'provider_slug' => 'azure',
    'upstream_model_id' => 'gpt-4o-prod',
    'activate' => [
        'workspace_id' => '550e8400-e29b-41d4-a716-446655440000'
    ],
    'base_url' => 'https://contoso.openai.azure.com',
    'declared_parameters' => [
        'temperature',
        'seed'
    ],
    'declared_region' => 'us',
    'declared_zdr' => true,
    'pricing' => [
        'cache_read' => '0.00000025',
        'cache_write' => '0.000003125',
        'completion' => '0.00001',
        'prompt' => '0.0000025'
    ],
    'settings' => [
        'context_length' => 128000,
        'reasoning' => [
                'supported' => true
        ]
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

	url := "https://openrouter.ai/api/v1/private-endpoints"

	payload := strings.NewReader("{\n  \"model_permaslug\": \"openai/gpt-4o-2024-08-06\",\n  \"provider_slug\": \"azure\",\n  \"upstream_model_id\": \"gpt-4o-prod\",\n  \"activate\": {\n    \"workspace_id\": \"550e8400-e29b-41d4-a716-446655440000\"\n  },\n  \"base_url\": \"https://contoso.openai.azure.com\",\n  \"declared_parameters\": [\n    \"temperature\",\n    \"seed\"\n  ],\n  \"declared_region\": \"us\",\n  \"declared_zdr\": true,\n  \"pricing\": {\n    \"cache_read\": \"0.00000025\",\n    \"cache_write\": \"0.000003125\",\n    \"completion\": \"0.00001\",\n    \"prompt\": \"0.0000025\"\n  },\n  \"settings\": {\n    \"context_length\": 128000,\n    \"reasoning\": {\n      \"supported\": true\n    }\n  }\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/private-endpoints")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"model_permaslug\": \"openai/gpt-4o-2024-08-06\",\n  \"provider_slug\": \"azure\",\n  \"upstream_model_id\": \"gpt-4o-prod\",\n  \"activate\": {\n    \"workspace_id\": \"550e8400-e29b-41d4-a716-446655440000\"\n  },\n  \"base_url\": \"https://contoso.openai.azure.com\",\n  \"declared_parameters\": [\n    \"temperature\",\n    \"seed\"\n  ],\n  \"declared_region\": \"us\",\n  \"declared_zdr\": true,\n  \"pricing\": {\n    \"cache_read\": \"0.00000025\",\n    \"cache_write\": \"0.000003125\",\n    \"completion\": \"0.00001\",\n    \"prompt\": \"0.0000025\"\n  },\n  \"settings\": {\n    \"context_length\": 128000,\n    \"reasoning\": {\n      \"supported\": true\n    }\n  }\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-endpoints")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"model_permaslug\": \"openai/gpt-4o-2024-08-06\",\n  \"provider_slug\": \"azure\",\n  \"upstream_model_id\": \"gpt-4o-prod\",\n  \"activate\": {\n    \"workspace_id\": \"550e8400-e29b-41d4-a716-446655440000\"\n  },\n  \"base_url\": \"https://contoso.openai.azure.com\",\n  \"declared_parameters\": [\n    \"temperature\",\n    \"seed\"\n  ],\n  \"declared_region\": \"us\",\n  \"declared_zdr\": true,\n  \"pricing\": {\n    \"cache_read\": \"0.00000025\",\n    \"cache_write\": \"0.000003125\",\n    \"completion\": \"0.00001\",\n    \"prompt\": \"0.0000025\"\n  },\n  \"settings\": {\n    \"context_length\": 128000,\n    \"reasoning\": {\n      \"supported\": true\n    }\n  }\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "created_at": "2026-09-24T10:30:00Z",
    "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
    "model_name": "OpenAI: GPT-4o",
    "model_permaslug": "openai/gpt-4o-2024-08-06",
    "model_slug": "openai/gpt-4o",
    "provider_name": "Azure",
    "status": "active",
    "declared_region": "us",
    "declared_zdr": true,
    "max_completion_tokens": 131072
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
  "data": {
    "endpoint": {
      "created_at": "2026-09-24T10:30:00Z",
      "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
      "model_name": "OpenAI: GPT-4o",
      "model_permaslug": "openai/gpt-4o-2024-08-06",
      "model_slug": "openai/gpt-4o",
      "provider_name": "Azure",
      "status": "active",
      "declared_region": "us",
      "declared_zdr": true,
      "max_completion_tokens": 131072
    },
    "validation": {
      "checks": [
        {
          "name": "auth_ok",
          "passed": true
        }
      ],
      "passed": true,
      "parameters": [
        {
          "parameter": "response_format",
          "supported": true
        }
      ]
    }
  },
  "error": {
    "code": 123,
    "message": "<string>"
  }
}
```

```json
{
  "error": {
    "code": 408,
    "message": "Operation timed out. Please try again later."
  }
}
```

```json
{
  "data": {
    "endpoint": {
      "created_at": "2026-09-24T10:30:00Z",
      "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
      "model_name": "OpenAI: GPT-4o",
      "model_permaslug": "openai/gpt-4o-2024-08-06",
      "model_slug": "openai/gpt-4o",
      "provider_name": "Azure",
      "status": "active",
      "declared_region": "us",
      "declared_zdr": true,
      "max_completion_tokens": 131072
    },
    "validation": {
      "checks": [
        {
          "name": "auth_ok",
          "passed": true
        }
      ],
      "passed": true,
      "parameters": [
        {
          "parameter": "response_format",
          "supported": true
        }
      ]
    }
  },
  "error": {
    "code": 123,
    "message": "<string>"
  }
}
```

```json
{
  "data": {
    "endpoint": {
      "created_at": "2026-09-24T10:30:00Z",
      "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
      "model_name": "OpenAI: GPT-4o",
      "model_permaslug": "openai/gpt-4o-2024-08-06",
      "model_slug": "openai/gpt-4o",
      "provider_name": "Azure",
      "status": "active",
      "declared_region": "us",
      "declared_zdr": true,
      "max_completion_tokens": 131072
    },
    "validation": {
      "checks": [
        {
          "name": "auth_ok",
          "passed": true
        }
      ],
      "passed": true,
      "parameters": [
        {
          "parameter": "response_format",
          "supported": true
        }
      ]
    }
  },
  "error": {
    "code": 123,
    "message": "<string>"
  }
}
```

```json
{
  "data": {
    "endpoint": {
      "created_at": "2026-09-24T10:30:00Z",
      "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
      "model_name": "OpenAI: GPT-4o",
      "model_permaslug": "openai/gpt-4o-2024-08-06",
      "model_slug": "openai/gpt-4o",
      "provider_name": "Azure",
      "status": "active",
      "declared_region": "us",
      "declared_zdr": true,
      "max_completion_tokens": 131072
    },
    "validation": {
      "checks": [
        {
          "name": "auth_ok",
          "passed": true
        }
      ],
      "passed": true,
      "parameters": [
        {
          "parameter": "response_format",
          "supported": true
        }
      ]
    }
  },
  "error": {
    "code": 123,
    "message": "<string>"
  }
}
```

```json
{
  "data": {
    "endpoint": {
      "created_at": "2026-09-24T10:30:00Z",
      "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
      "model_name": "OpenAI: GPT-4o",
      "model_permaslug": "openai/gpt-4o-2024-08-06",
      "model_slug": "openai/gpt-4o",
      "provider_name": "Azure",
      "status": "active",
      "declared_region": "us",
      "declared_zdr": true,
      "max_completion_tokens": 131072
    },
    "validation": {
      "checks": [
        {
          "name": "auth_ok",
          "passed": true
        }
      ],
      "passed": true,
      "parameters": [
        {
          "parameter": "response_format",
          "supported": true
        }
      ]
    }
  },
  "error": {
    "code": 123,
    "message": "<string>"
  }
}
```
