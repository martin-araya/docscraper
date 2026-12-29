Get a speech-to-text model

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}",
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

	url := "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
{
  "created": 1758000000,
  "description": "General-purpose speech recognition model.",
  "endpoints": [
    {
      "input_modalities": [
        {
          "type": "audio"
        }
      ],
      "output_modalities": [
        {
          "supported_parameters": {
            "response_format": {
              "type": "enum",
              "values": [
                "json",
                "verbose_json"
              ]
            },
            "timestamp_granularities": {
              "items": {
                "type": "enum",
                "values": [
                  "word",
                  "segment"
                ]
              },
              "type": "array"
            }
          },
          "type": "transcription"
        }
      ],
      "provider_name": "OpenAI",
      "provider_slug": "openai"
    }
  ],
  "id": "openai/whisper-1",
  "input_modalities": [
    {
      "type": "audio"
    }
  ],
  "name": "OpenAI: Whisper",
  "output_modalities": [
    {
      "supported_parameters": {
        "response_format": {
          "type": "enum",
          "values": [
            "json",
            "verbose_json"
          ]
        },
        "timestamp_granularities": {
          "items": {
            "type": "enum",
            "values": [
              "word",
              "segment"
            ]
          },
          "type": "array"
        }
      },
      "type": "transcription"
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
transcriptions
/
models
/
{author}
/
{slug}
Get a speech-to-text model

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}
```

```python
import requests

url = "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}"

response = requests.get(url)

print(response.text)
```

```javascript
const options = {method: 'GET'};

fetch('https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}",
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

	url := "https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/audio/transcriptions/models/{author}/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```

```json
{
  "created": 1758000000,
  "description": "General-purpose speech recognition model.",
  "endpoints": [
    {
      "input_modalities": [
        {
          "type": "audio"
        }
      ],
      "output_modalities": [
        {
          "supported_parameters": {
            "response_format": {
              "type": "enum",
              "values": [
                "json",
                "verbose_json"
              ]
            },
            "timestamp_granularities": {
              "items": {
                "type": "enum",
                "values": [
                  "word",
                  "segment"
                ]
              },
              "type": "array"
            }
          },
          "type": "transcription"
        }
      ],
      "provider_name": "OpenAI",
      "provider_slug": "openai"
    }
  ],
  "id": "openai/whisper-1",
  "input_modalities": [
    {
      "type": "audio"
    }
  ],
  "name": "OpenAI: Whisper",
  "output_modalities": [
    {
      "supported_parameters": {
        "response_format": {
          "type": "enum",
          "values": [
            "json",
            "verbose_json"
          ]
        },
        "timestamp_granularities": {
          "items": {
            "type": "enum",
            "values": [
              "word",
              "segment"
            ]
          },
          "type": "array"
        }
      },
      "type": "transcription"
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
`"whisper-1"`
#### Response

A speech-to-text model and its endpoints
A speech-to-text model: its endpoints' members widened across endpoints, plus each endpoint with its own.
[](#response-created)
created
integer
required
Unix seconds when the model was added
[](#response-description)
description
string
required
[](#response-endpoints)
endpoints
object\[\]
required
Minimum array length
: 
`1`
> **Show child attributes**
[](#response-id)
id
string
required
Example:

`"openai/whisper-1"`
[](#response-input-modalities)
input_modalities
object\[\]
required
Typed inputs the model accepts, following the Models API V2 document.
Minimum array length
: 
`1`
> **Show child attributes**
[](#response-name)
name
string
required
Example:

`` "OpenAI: Whisper" ``
[](#response-output-modalities)
output_modalities
object\[\]
required
Typed outputs with the /api/v1/audio/transcriptions request fields each accepts, following the Models API V2 document.
Minimum array length
: 
`1`
> **Show child attributes**
