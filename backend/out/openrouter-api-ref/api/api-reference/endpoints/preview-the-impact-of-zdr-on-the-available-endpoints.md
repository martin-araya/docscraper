Preview the impact of ZDR on the available endpoints

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/endpoints/zdr \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/endpoints/zdr"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/endpoints/zdr', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/endpoints/zdr",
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

	url := "https://openrouter.ai/api/v1/endpoints/zdr"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/endpoints/zdr")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/endpoints/zdr")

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
      "context_length": 8192,
      "latency_last_30m": {
        "p50": 0.25,
        "p75": 0.35,
        "p90": 0.48,
        "p99": 0.85
      },
      "max_completion_tokens": 4096,
      "max_prompt_tokens": 8192,
      "model_id": "openai/gpt-4",
      "model_name": "GPT-4",
      "name": "OpenAI: GPT-4",
      "native_tools": {},
      "pricing": {
        "completion": "0.00006",
        "image": "0",
        "prompt": "0.00003",
        "request": "0"
      },
      "provider_name": "OpenAI",
      "quantization": "fp16",
      "safety_retention": false,
      "status": 0,
      "supported_parameters": [
        "temperature",
        "top_p",
        "max_tokens"
      ],
      "supports_diarization": false,
      "supports_image_reference": false,
      "supports_implicit_caching": true,
      "supports_multiple_audio_references": false,
      "supports_voice_cloning": false,
      "tag": "openai",
      "throughput_last_30m": {
        "p50": 45.2,
        "p75": 38.5,
        "p90": 28.3,
        "p99": 15.1
      },
      "uptime_last_1d": 99.8,
      "uptime_last_30m": 99.5,
      "uptime_last_5m": 100
    }
  ]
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

```json
{
  "error": {
    "code": 503,
    "message": "Service temporarily unavailable"
  }
}
```
GET
/
endpoints
/
zdr
Preview the impact of ZDR on the available endpoints

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/endpoints/zdr \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/endpoints/zdr"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/endpoints/zdr', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/endpoints/zdr",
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

	url := "https://openrouter.ai/api/v1/endpoints/zdr"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/endpoints/zdr")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/endpoints/zdr")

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
      "context_length": 8192,
      "latency_last_30m": {
        "p50": 0.25,
        "p75": 0.35,
        "p90": 0.48,
        "p99": 0.85
      },
      "max_completion_tokens": 4096,
      "max_prompt_tokens": 8192,
      "model_id": "openai/gpt-4",
      "model_name": "GPT-4",
      "name": "OpenAI: GPT-4",
      "native_tools": {},
      "pricing": {
        "completion": "0.00006",
        "image": "0",
        "prompt": "0.00003",
        "request": "0"
      },
      "provider_name": "OpenAI",
      "quantization": "fp16",
      "safety_retention": false,
      "status": 0,
      "supported_parameters": [
        "temperature",
        "top_p",
        "max_tokens"
      ],
      "supports_diarization": false,
      "supports_image_reference": false,
      "supports_implicit_caching": true,
      "supports_multiple_audio_references": false,
      "supports_voice_cloning": false,
      "tag": "openai",
      "throughput_last_30m": {
        "p50": 45.2,
        "p75": 38.5,
        "p90": 28.3,
        "p99": 15.1
      },
      "uptime_last_1d": 99.8,
      "uptime_last_30m": 99.5,
      "uptime_last_5m": 100
    }
  ]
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

```json
{
  "error": {
    "code": 503,
    "message": "Service temporarily unavailable"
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

Returns a list of endpoints
[](#response-data)
data
object\[\]
required
> **Show child attributes**
