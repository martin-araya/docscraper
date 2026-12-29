Update a private endpoint

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/private-endpoints/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "declared_parameters": [
    "seed"
  ],
  "settings": {
    "context_length": 128000
  }
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-endpoints/{id}"

payload = {
    "declared_parameters": ["seed"],
    "settings": { "context_length": 128000 }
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
  body: JSON.stringify({declared_parameters: ['seed'], settings: {context_length: 128000}})
};

fetch('https://openrouter.ai/api/v1/private-endpoints/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/private-endpoints/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'declared_parameters' => [
        'seed'
    ],
    'settings' => [
        'context_length' => 128000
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

	url := "https://openrouter.ai/api/v1/private-endpoints/{id}"

	payload := strings.NewReader("{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/private-endpoints/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-endpoints/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "base_url": "https://contoso.openai.azure.com",
    "declared_parameters": [
      "temperature",
      "seed"
    ],
    "declared_region": "us",
    "declared_zdr": true,
    "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
    "max_completion_tokens": 131072,
    "model_name": "OpenAI: GPT-4o",
    "model_permaslug": "openai/gpt-4o-2024-08-06",
    "model_slug": "openai/gpt-4o",
    "pricing": {
      "cache_read": "0.00000025",
      "cache_write": "0.000003125",
      "completion": "0.00001",
      "prompt": "0.0000025"
    },
    "provider_name": "Azure",
    "provider_slug": "azure",
    "settings": {
      "completions": {
        "chat": true,
        "text": false
      },
      "context_length": 128000,
      "excluded_parameters": [
        "logit_bias"
      ],
      "inputs": {
        "audio": false,
        "base64_files": null,
        "base64_images": true,
        "file_urls": null,
        "image_urls": true
      },
      "max_completion_tokens": 16384,
      "max_prompt_tokens": null,
      "prompt_caching": {
        "cache_control": false,
        "prompt_cache_key": false
      },
      "quantization": "bf16",
      "reasoning": {
        "return_mechanism": "reasoning",
        "supported": true
      },
      "tool_choice": {
        "auto": true,
        "function": false,
        "none": true,
        "required": true
      }
    },
    "status": "active",
    "tested_parameters": [
      "tools",
      "tool_choice",
      "response_format"
    ],
    "upstream_model_id": "gpt-4o-prod"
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
    "code": 408,
    "message": "Operation timed out. Please try again later."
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
    "code": 422,
    "message": "Invalid argument"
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

```json
{
  "error": {
    "code": 502,
    "message": "Provider returned error"
  }
}
```
PATCH
/
private-endpoints
/
{id}
Update a private endpoint

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/private-endpoints/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "declared_parameters": [
    "seed"
  ],
  "settings": {
    "context_length": 128000
  }
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-endpoints/{id}"

payload = {
    "declared_parameters": ["seed"],
    "settings": { "context_length": 128000 }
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
  body: JSON.stringify({declared_parameters: ['seed'], settings: {context_length: 128000}})
};

fetch('https://openrouter.ai/api/v1/private-endpoints/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/private-endpoints/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'declared_parameters' => [
        'seed'
    ],
    'settings' => [
        'context_length' => 128000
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

	url := "https://openrouter.ai/api/v1/private-endpoints/{id}"

	payload := strings.NewReader("{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/private-endpoints/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-endpoints/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"declared_parameters\": [\n    \"seed\"\n  ],\n  \"settings\": {\n    \"context_length\": 128000\n  }\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "base_url": "https://contoso.openai.azure.com",
    "declared_parameters": [
      "temperature",
      "seed"
    ],
    "declared_region": "us",
    "declared_zdr": true,
    "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
    "max_completion_tokens": 131072,
    "model_name": "OpenAI: GPT-4o",
    "model_permaslug": "openai/gpt-4o-2024-08-06",
    "model_slug": "openai/gpt-4o",
    "pricing": {
      "cache_read": "0.00000025",
      "cache_write": "0.000003125",
      "completion": "0.00001",
      "prompt": "0.0000025"
    },
    "provider_name": "Azure",
    "provider_slug": "azure",
    "settings": {
      "completions": {
        "chat": true,
        "text": false
      },
      "context_length": 128000,
      "excluded_parameters": [
        "logit_bias"
      ],
      "inputs": {
        "audio": false,
        "base64_files": null,
        "base64_images": true,
        "file_urls": null,
        "image_urls": true
      },
      "max_completion_tokens": 16384,
      "max_prompt_tokens": null,
      "prompt_caching": {
        "cache_control": false,
        "prompt_cache_key": false
      },
      "quantization": "bf16",
      "reasoning": {
        "return_mechanism": "reasoning",
        "supported": true
      },
      "tool_choice": {
        "auto": true,
        "function": false,
        "none": true,
        "required": true
      }
    },
    "status": "active",
    "tested_parameters": [
      "tools",
      "tool_choice",
      "response_format"
    ],
    "upstream_model_id": "gpt-4o-prod"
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
    "code": 408,
    "message": "Operation timed out. Please try again later."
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
    "code": 422,
    "message": "Invalid argument"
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

```json
{
  "error": {
    "code": 502,
    "message": "Provider returned error"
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

Stable identifier of the private endpoint.
Example:
`"5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11"`
#### Body
application/json

Only the fields present change. `base_url` and `upstream_model_id` are accepted on a draft only; `declared_zdr` and `declared_region` on drafts and active endpoints; `pricing` and `declared_parameters` replace their value; `settings` is itself a partial update where `null` clears a limit or restores the provider default.
[](#body-base-url)
base_url
string
HTTPS base URL of your deployment. Required unless the provider derives its URL from the BYOK credential (Azure, Amazon Bedrock, Google Vertex).
Minimum string length
: 
`1`
Example:
`"https://contoso.openai.azure.com"`
[](#body-declared-parameters)
declared_parameters
enum\<string\>\[\]
Parameters the upstream supports beyond the tested ones. Replaces the earlier declaration; tested parameters stay. Order and repeated names are ignored, but the list holds at most as many entries as there are declarable parameters, repeats included. `tool_choice` requires `tools` to be tested or declared.
Maximum array length
: 
`26`
A chat request parameter the endpoint accepts.
Available options
:
`temperature`
,
`top_p`
,
`top_k`
,
`min_p`
,
`top_a`
,
`frequency_penalty`
,
`presence_penalty`
,
`repetition_penalty`
,
`max_tokens`
,
`max_completion_tokens`
,
`logit_bias`
,
`logprobs`
,
`top_logprobs`
,
`prediction`
,
`seed`
,
`response_format`
,
`structured_outputs`
,
`strict_tool_schemas`
,
`stop`
,
`tools`
,
`tool_choice`
,
`parallel_tool_calls`
,
`reasoning`
,
`reasoning_effort`
,
`web_search_options`
,
`verbosity`
Example:
```json
["temperature", "seed"]
```json
[](#body-declared-region-one-of-0)
declared_region
enum\<string\> | null

Attest where this deployment processes data.
Available options
:
`global`
,
`europe`
,
`us`
,
`null`
Example:
`"us"`
[](#body-declared-zdr-one-of-0)
declared_zdr
boolean | null
Attest that this deployment retains no prompt or completion data.
[](#body-pricing)
pricing
object
Replaces the whole pricing object: omitting `cache_read` or `cache_write` reverts that rate to the pricing strategy default.
> **Show child attributes**
Example:

```json
{
  "cache_read": "0.00000025",
  "cache_write": "0.000003125",
  "completion": "0.00001",
  "prompt": "0.0000025"
}
```json
[](#body-settings)
settings
object

Only the fields present change; an omitted field keeps its stored value and `null` clears a limit or reverts a flag to the provider default.
> **Show child attributes**
Example:

```json
{
  "context_length": 128000,
  "reasoning": { "supported": true }
}
```json
[](#body-upstream-model-id)
upstream_model_id
string

Model or deployment identifier sent to the upstream provider.
Minimum string length
: 
`1`
Example:
`"gpt-4o-prod"`
#### Response

The updated endpoint
[](#response-data)
data
object
required
> **Show child attributes**
Example:

```json
{
  "base_url": "https://contoso.openai.azure.com",
  "declared_parameters": ["temperature", "seed"],
  "declared_region": "us",
  "declared_zdr": true,
  "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",
  "max_completion_tokens": 131072,
  "model_name": "OpenAI: GPT-4o",
  "model_permaslug": "openai/gpt-4o-2024-08-06",
  "model_slug": "openai/gpt-4o",
  "pricing": {
    "cache_read": "0.00000025",
    "cache_write": "0.000003125",
    "completion": "0.00001",
    "prompt": "0.0000025"
  },
  "provider_name": "Azure",
  "provider_slug": "azure",
  "settings": {
    "completions": { "chat": true, "text": false },
    "context_length": 128000,
    "excluded_parameters": ["logit_bias"],
    "inputs": {
      "audio": false,
      "base64_files": null,
      "base64_images": true,
      "file_urls": null,
      "image_urls": true
    },
    "max_completion_tokens": 16384,
    "max_prompt_tokens": null,
    "prompt_caching": {
      "cache_control": false,
      "prompt_cache_key": false
    },
    "quantization": "bf16",
    "reasoning": {
      "return_mechanism": "reasoning",
      "supported": true
    },
    "tool_choice": {
      "auto": true,
      "function": false,
      "none": true,
      "required": true
    }
  },
  "status": "active",
  "tested_parameters": ["tools", "tool_choice", "response_format"],
  "upstream_model_id": "gpt-4o-prod"
}
```text
