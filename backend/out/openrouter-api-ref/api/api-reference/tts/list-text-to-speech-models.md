List text-to-speech models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/speech/models
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/speech/models"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/speech/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/speech/models",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://openrouter.ai/api/v1/audio/speech/models"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/speech/models")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/speech/models")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [
    {
      "created": 1742428800,
      "description": "Text-to-speech model with steerable delivery.",
      "endpoints": [
        {
          "input_modalities": [
            {
              "type": "text"
            }
          ],
          "output_modalities": [
            {
              "supported_parameters": {
                "instructions": {
                  "type": "unknown"
                },
                "response_format": {
                  "type": "enum",
                  "values": [
                    "mp3",
                    "pcm"
                  ]
                },
                "speed": {
                  "max": 4,
                  "min": 0.25,
                  "type": "range"
                },
                "voice": {
                  "type": "enum",
                  "values": [
                    "alloy",
                    "coral"
                  ]
                }
              },
              "type": "speech"
            }
          ],
          "provider_name": "OpenAI",
          "provider_slug": "openai"
        }
      ],
      "id": "openai/gpt-4o-mini-tts",
      "input_modalities": [
        {
          "type": "text"
        }
      ],
      "name": "OpenAI: GPT-4o mini TTS",
      "output_modalities": [
        {
          "supported_parameters": {
            "instructions": {
              "type": "unknown"
            },
            "response_format": {
              "type": "enum",
              "values": [
                "mp3",
                "pcm"
              ]
            },
            "speed": {
              "max": 4,
              "min": 0.25,
              "type": "range"
            },
            "voice": {
              "type": "enum",
              "values": [
                "alloy",
                "coral"
              ]
            }
          },
          "type": "speech"
        }
      ]
    }
  ]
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
audio
/
speech
/
models
List text-to-speech models

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/speech/models
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/speech/models"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/speech/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/speech/models",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://openrouter.ai/api/v1/audio/speech/models"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/speech/models")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/speech/models")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [
    {
      "created": 1742428800,
      "description": "Text-to-speech model with steerable delivery.",
      "endpoints": [
        {
          "input_modalities": [
            {
              "type": "text"
            }
          ],
          "output_modalities": [
            {
              "supported_parameters": {
                "instructions": {
                  "type": "unknown"
                },
                "response_format": {
                  "type": "enum",
                  "values": [
                    "mp3",
                    "pcm"
                  ]
                },
                "speed": {
                  "max": 4,
                  "min": 0.25,
                  "type": "range"
                },
                "voice": {
                  "type": "enum",
                  "values": [
                    "alloy",
                    "coral"
                  ]
                }
              },
              "type": "speech"
            }
          ],
          "provider_name": "OpenAI",
          "provider_slug": "openai"
        }
      ],
      "id": "openai/gpt-4o-mini-tts",
      "input_modalities": [
        {
          "type": "text"
        }
      ],
      "name": "OpenAI: GPT-4o mini TTS",
      "output_modalities": [
        {
          "supported_parameters": {
            "instructions": {
              "type": "unknown"
            },
            "response_format": {
              "type": "enum",
              "values": [
                "mp3",
                "pcm"
              ]
            },
            "speed": {
              "max": 4,
              "min": 0.25,
              "type": "range"
            },
            "voice": {
              "type": "enum",
              "values": [
                "alloy",
                "coral"
              ]
            }
          },
          "type": "speech"
        }
      ]
    }
  ]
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

#### Response

List of text-to-speech models
List of text-to-speech models, each with its endpoints.
[](#response-data)
data
object\[\]
required
> **Show child attributes**
