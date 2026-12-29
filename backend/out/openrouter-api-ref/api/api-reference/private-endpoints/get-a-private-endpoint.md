Get a private endpoint

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/private-endpoints/{id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-endpoints/{id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://openrouter.ai/api/v1/private-endpoints/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/private-endpoints/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-endpoints/{id}")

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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
private-endpoints
/
{id}
Get a private endpoint

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/private-endpoints/{id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-endpoints/{id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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

	url := "https://openrouter.ai/api/v1/private-endpoints/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/private-endpoints/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-endpoints/{id}")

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

Stable identifier of the private endpoint.
Example:
`"5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11"`
#### Response

The private endpoint
[](#response-data)
data
object
required
> **Show child attributes**
Example:

```json
{  "base_url": "https://contoso.openai.azure.com",  "declared_parameters": ["temperature", "seed"],  "declared_region": "us",  "declared_zdr": true,  "id": "5b1c4c4e-7d0a-4a8e-9f3a-2d6c1b0e8a11",  "max_completion_tokens": 131072,  "model_name": "OpenAI: GPT-4o",  "model_permaslug": "openai/gpt-4o-2024-08-06",  "model_slug": "openai/gpt-4o",  "pricing": {    "cache_read": "0.00000025",    "cache_write": "0.000003125",    "completion": "0.00001",    "prompt": "0.0000025"  },  "provider_name": "Azure",  "provider_slug": "azure",  "settings": {    "completions": { "chat": true, "text": false },    "context_length": 128000,    "excluded_parameters": ["logit_bias"],    "inputs": {      "audio": false,      "base64_files": null,      "base64_images": true,      "file_urls": null,      "image_urls": true    },    "max_completion_tokens": 16384,    "max_prompt_tokens": null,    "prompt_caching": {      "cache_control": false,      "prompt_cache_key": false    },    "quantization": "bf16",    "reasoning": {      "return_mechanism": "reasoning",      "supported": true    },    "tool_choice": {      "auto": true,      "function": false,      "none": true,      "required": true    }  },  "status": "active",  "tested_parameters": ["tools", "tool_choice", "response_format"],  "upstream_model_id": "gpt-4o-prod"}
```
