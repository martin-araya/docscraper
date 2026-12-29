List image generation models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/images/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/images/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/images/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/images/models",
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

	url := "https://openrouter.ai/api/v1/images/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/images/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/images/models")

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
        "output_modalities": [
          "image"
        ]
      },
      "created": 1692901234,
      "description": "A text-to-image model.",
      "endpoints": "/api/v1/images/models/bytedance-seed/seedream-4.5/endpoints",
      "id": "bytedance-seed/seedream-4.5",
      "input_modalities": [
        {
          "type": "text"
        },
        {
          "supported_inputs": {
            "references": {
              "max": 14,
              "min": 0,
              "type": "integer"
            }
          },
          "type": "image"
        }
      ],
      "name": "Seedream 4.5",
      "output_modalities": [
        {
          "streaming": false,
          "supported_parameters": {
            "resolution": {
              "type": "enum",
              "values": [
                "1K",
                "2K",
                "4K"
              ]
            },
            "seed": {
              "type": "integer"
            }
          },
          "type": "image"
        }
      ],
      "supported_parameters": {
        "input_references": {
          "max": 14,
          "min": 0,
          "type": "range"
        },
        "resolution": {
          "type": "enum",
          "values": [
            "1K",
            "2K",
            "4K"
          ]
        },
        "seed": {
          "type": "boolean"
        }
      },
      "supports_streaming": false
    }
  ]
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
images
/
models
List image generation models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/images/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/images/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/images/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/images/models",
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

	url := "https://openrouter.ai/api/v1/images/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/images/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/images/models")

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
        "output_modalities": [
          "image"
        ]
      },
      "created": 1692901234,
      "description": "A text-to-image model.",
      "endpoints": "/api/v1/images/models/bytedance-seed/seedream-4.5/endpoints",
      "id": "bytedance-seed/seedream-4.5",
      "input_modalities": [
        {
          "type": "text"
        },
        {
          "supported_inputs": {
            "references": {
              "max": 14,
              "min": 0,
              "type": "integer"
            }
          },
          "type": "image"
        }
      ],
      "name": "Seedream 4.5",
      "output_modalities": [
        {
          "streaming": false,
          "supported_parameters": {
            "resolution": {
              "type": "enum",
              "values": [
                "1K",
                "2K",
                "4K"
              ]
            },
            "seed": {
              "type": "integer"
            }
          },
          "type": "image"
        }
      ],
      "supported_parameters": {
        "input_references": {
          "max": 14,
          "min": 0,
          "type": "range"
        },
        "resolution": {
          "type": "enum",
          "values": [
            "1K",
            "2K",
            "4K"
          ]
        },
        "seed": {
          "type": "boolean"
        }
      },
      "supports_streaming": false
    }
  ]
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
#### Response

List of image generation models
List of image generation models.
[](#response-data)
data
object\[\]
required
> **Show child attributes**
