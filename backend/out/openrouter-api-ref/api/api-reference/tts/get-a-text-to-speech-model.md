Get a text-to-speech model

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}",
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

	url := "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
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
/
{author}
/
{slug}
Get a text-to-speech model

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}",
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

	url := "https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/speech/models/{author}/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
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

#### Path Parameters
[](#parameter-author)
author
string
required

Model author/organization
Example:
`"openai"`
[](#parameter-slug)
slug
string
required
Model slug
Example:
`"gpt-4o-mini-tts"`
#### Response

A text-to-speech model and its endpoints
A text-to-speech model. Its members are the envelope of its endpoints': enums are unioned and ranges widened, so a value inside a range may be accepted by no single endpoint. Each record in `endpoints` lists exactly what that endpoint accepts.
[](#response-created)
created
integer
required
Unix timestamp (seconds) of when the model was created
[](#response-description)
description
string
required
[](#response-endpoints)
endpoints
object\[\]
required
Each endpoint serving the model, with exactly the inputs and parameters it accepts. Some endpoints route only after the caller accepts a provider requirement such as a self-attestation; until then, a request to them is rejected with a 403 that names the requirement.
> **Show child attributes**
[](#response-id)
id
string
required

Model slug
Example:
`"openai/gpt-4o-mini-tts"`
[](#response-input-modalities)
input_modalities
object\[\]
required
An input the model accepts. `audio` and `image` are `input_references` for voice cloning and voice design, and `audio` is also the clip `separate_tracks` splits; `video` is a reference video the generated audio is made for.
> **Show child attributes**
Example:

```json
{ "type": "text" }
```
[](#response-name)
name
string
required
Example:

`` "OpenAI: GPT-4o mini TTS" ``
[](#response-output-modalities)
output_modalities
object\[\]
required
> **Show child attributes**
