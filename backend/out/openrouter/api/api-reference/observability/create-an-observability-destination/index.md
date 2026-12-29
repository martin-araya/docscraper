Create an observability destination

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/observability/destinations \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "baseUrl": "https://us.cloud.langfuse.com",
    "publicKey": "pk-l...EfGh",
    "secretKey": "sk-l...AbCd"
  },
  "name": "Production Langfuse",
  "type": "langfuse"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/observability/destinations"

payload = {
    "config": {
        "baseUrl": "https://us.cloud.langfuse.com",
        "publicKey": "pk-l...EfGh",
        "secretKey": "sk-l...AbCd"
    },
    "name": "Production Langfuse",
    "type": "langfuse"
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
      baseUrl: 'https://us.cloud.langfuse.com',
      publicKey: 'pk-l...EfGh',
      secretKey: 'sk-l...AbCd'
    },
    name: 'Production Langfuse',
    type: 'langfuse'
  })
};

fetch('https://openrouter.ai/api/v1/observability/destinations', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/observability/destinations",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'baseUrl' => 'https://us.cloud.langfuse.com',
        'publicKey' => 'pk-l...EfGh',
        'secretKey' => 'sk-l...AbCd'
    ],
    'name' => 'Production Langfuse',
    'type' => 'langfuse'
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

	url := "https://openrouter.ai/api/v1/observability/destinations"

	payload := strings.NewReader("{\n  \"config\": {\n    \"baseUrl\": \"https://us.cloud.langfuse.com\",\n    \"publicKey\": \"pk-l...EfGh\",\n    \"secretKey\": \"sk-l...AbCd\"\n  },\n  \"name\": \"Production Langfuse\",\n  \"type\": \"langfuse\"\n}")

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
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/observability/destinations")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"baseUrl\": \"https://us.cloud.langfuse.com\",\n    \"publicKey\": \"pk-l...EfGh\",\n    \"secretKey\": \"sk-l...AbCd\"\n  },\n  \"name\": \"Production Langfuse\",\n  \"type\": \"langfuse\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/observability/destinations")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"baseUrl\": \"https://us.cloud.langfuse.com\",\n    \"publicKey\": \"pk-l...EfGh\",\n    \"secretKey\": \"sk-l...AbCd\"\n  },\n  \"name\": \"Production Langfuse\",\n  \"type\": \"langfuse\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "api_key_hashes": null,
    "broadcast_generation_cost": false,
    "broadcast_generation_cost_allocation": false,
    "broadcast_generation_identity": false,
    "broadcast_generation_request_context": false,
    "config": {
      "baseUrl": "https://us.cloud.langfuse.com",
      "publicKey": "pk-l...EfGh",
      "secretKey": "sk-l...AbCd"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "enabled": true,
    "filter_rules": null,
    "id": "99999999-aaaa-bbbb-cccc-dddddddddddd",
    "name": "Production Langfuse",
    "privacy_mode": false,
    "regions": [
      "global"
    ],
    "sampling_rate": 1,
    "type": "langfuse",
    "updated_at": "2025-08-24T15:45:00Z",
    "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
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
