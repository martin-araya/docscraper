List all rerank models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/rerank/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/rerank/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/rerank/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/rerank/models",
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

	url := "https://openrouter.ai/api/v1/rerank/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/rerank/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/rerank/models")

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
      "architecture": {
        "input_modalities": [
          "text"
        ],
        "instruct_type": null,
        "modality": "text->rerank",
        "output_modalities": [
          "rerank"
        ],
        "tokenizer": "Other"
      },
      "canonical_slug": "cohere/rerank-v3.5",
      "context_length": 4096,
      "created": 1733356800,
      "default_parameters": null,
      "description": "Cohere multilingual rerank model.",
      "endpoints": [
        "/api/v1/rerank"
      ],
      "expiration_date": null,
      "id": "cohere/rerank-v3.5",
      "input_modalities": [
        {
          "supported_inputs": {
            "max_context_length": {
              "unit": "token",
              "value": 4096
            }
          },
          "type": "text"
        }
      ],
      "is_open_weight": false,
      "knowledge_cutoff": null,
      "links": {
        "details": "/api/v1/models/cohere/rerank-v3.5/endpoints"
      },
      "name": "Cohere: Rerank v3.5",
      "output_modalities": [
        {
          "supported_parameters": {
            "top_n": {
              "min": 1,
              "type": "integer"
            }
          },
          "type": "rerank"
        }
      ],
      "per_request_limits": null,
      "pricing": {
        "completion": "0",
        "image": "0",
        "prompt": "0",
        "request": "0.002"
      },
      "supported_parameters": [],
      "supported_voices": null,
      "top_provider": {
        "context_length": 4096,
        "is_moderated": false,
        "max_completion_tokens": null
      }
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
rerank
/
models
List all rerank models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/rerank/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/rerank/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/rerank/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/rerank/models",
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

	url := "https://openrouter.ai/api/v1/rerank/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/rerank/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/rerank/models")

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
      "architecture": {
        "input_modalities": [
          "text"
        ],
        "instruct_type": null,
        "modality": "text->rerank",
        "output_modalities": [
          "rerank"
        ],
        "tokenizer": "Other"
      },
      "canonical_slug": "cohere/rerank-v3.5",
      "context_length": 4096,
      "created": 1733356800,
      "default_parameters": null,
      "description": "Cohere multilingual rerank model.",
      "endpoints": [
        "/api/v1/rerank"
      ],
      "expiration_date": null,
      "id": "cohere/rerank-v3.5",
      "input_modalities": [
        {
          "supported_inputs": {
            "max_context_length": {
              "unit": "token",
              "value": 4096
            }
          },
          "type": "text"
        }
      ],
      "is_open_weight": false,
      "knowledge_cutoff": null,
      "links": {
        "details": "/api/v1/models/cohere/rerank-v3.5/endpoints"
      },
      "name": "Cohere: Rerank v3.5",
      "output_modalities": [
        {
          "supported_parameters": {
            "top_n": {
              "min": 1,
              "type": "integer"
            }
          },
          "type": "rerank"
        }
      ],
      "per_request_limits": null,
      "pricing": {
        "completion": "0",
        "image": "0",
        "prompt": "0",
        "request": "0.002"
      },
      "supported_parameters": [],
      "supported_voices": null,
      "top_provider": {
        "context_length": 4096,
        "is_moderated": false,
        "max_completion_tokens": null
      }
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
[](#parameter-one-of-0)
offset
integer | null
default:
0

Number of records to skip for pagination. When both offset and limit are omitted, the full list is returned
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-limit)
limit
integer
default:
500
Maximum number of records to return (max 1000). When both offset and limit are omitted, the full list is returned
Required range
: 
`` 1 <= x <= 1000 ``
Example:
`500`
#### Response

Returns a list of rerank models
List of available rerank models
[](#response-data)
data
object\[\]
required
List of available rerank models
> **Show child attributes**
Example:

```json
[  {    "architecture": {      "input_modalities": ["text"],      "instruct_type": "chatml",      "modality": "text->text",      "output_modalities": ["text"],      "tokenizer": "GPT"    },    "canonical_slug": "openai/gpt-4",    "context_length": 8192,    "created": 1692901234,    "default_parameters": null,    "description": "GPT-4 is a large multimodal model that can solve difficult problems with greater accuracy.",    "endpoints": [      "/api/v1/chat/completions",      "/api/v1/completions",      "/api/v1/messages",      "/api/v1/responses"    ],    "expiration_date": null,    "id": "openai/gpt-4",    "is_open_weight": false,    "knowledge_cutoff": null,    "links": {      "details": "/api/v1/models/openai/gpt-4/endpoints"    },    "name": "GPT-4",    "per_request_limits": null,    "pricing": {      "completion": "0.00006",      "image": "0",      "prompt": "0.00003",      "request": "0"    },    "supported_parameters": ["temperature", "top_p", "max_tokens"],    "supported_voices": null,    "top_provider": {      "context_length": 8192,      "is_moderated": true,      "max_completion_tokens": 4096    }  }]
```
[](#response-links)
links
object
required

Pagination links
> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of models matching the query
Example:
`150`
