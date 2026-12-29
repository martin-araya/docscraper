List server tools

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/tools \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/tools"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/tools', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/tools",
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

	url := "https://openrouter.ai/api/v1/tools"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/tools")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/tools")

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
      "aliases": [
        {
          "api_formats": [
            "responses"
          ],
          "output_names": [
            {
              "api_format": "responses",
              "type": "web_search_call",
              "name": "web_search"
            }
          ],
          "type": "web_search_20250305"
        }
      ],
      "default_engine": "native",
      "docs_url": "<string>",
      "engines": [
        {
          "byok": "none",
          "data_regions": [
            "global",
            "us"
          ],
          "default_mode": "auto",
          "executed_by": "openrouter",
          "id": "exa",
          "name": "Exa",
          "pricing": [
            {
              "max_units_per_call": 123,
              "mode": "auto",
              "price": "0.007",
              "unit": "request"
            }
          ],
          "pricing_doc_url": null,
          "pricing_source": "openrouter"
        }
      ],
      "fallback_engine": "exa",
      "id": "openrouter:web_search",
      "input_schema": {
        "properties": {},
        "type": "object"
      },
      "name": "Web search",
      "native_support": {
        "endpoint_count": 18,
        "model_count": 12
      },
      "output_schema": {
        "properties": {},
        "type": "object"
      },
      "parameters_schema": {
        "properties": {},
        "type": "object"
      },
      "status": "active",
      "summary": "<string>",
      "supported_api_formats": [
        "responses"
      ],
      "tool_description": "<string>"
    }
  ],
  "links": {
    "next": null
  },
  "total_count": 12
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
tools
List server tools

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/tools \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/tools"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/tools', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/tools",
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

	url := "https://openrouter.ai/api/v1/tools"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/tools")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/tools")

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
      "aliases": [
        {
          "api_formats": [
            "responses"
          ],
          "output_names": [
            {
              "api_format": "responses",
              "type": "web_search_call",
              "name": "web_search"
            }
          ],
          "type": "web_search_20250305"
        }
      ],
      "default_engine": "native",
      "docs_url": "<string>",
      "engines": [
        {
          "byok": "none",
          "data_regions": [
            "global",
            "us"
          ],
          "default_mode": "auto",
          "executed_by": "openrouter",
          "id": "exa",
          "name": "Exa",
          "pricing": [
            {
              "max_units_per_call": 123,
              "mode": "auto",
              "price": "0.007",
              "unit": "request"
            }
          ],
          "pricing_doc_url": null,
          "pricing_source": "openrouter"
        }
      ],
      "fallback_engine": "exa",
      "id": "openrouter:web_search",
      "input_schema": {
        "properties": {},
        "type": "object"
      },
      "name": "Web search",
      "native_support": {
        "endpoint_count": 18,
        "model_count": 12
      },
      "output_schema": {
        "properties": {},
        "type": "object"
      },
      "parameters_schema": {
        "properties": {},
        "type": "object"
      },
      "status": "active",
      "summary": "<string>",
      "supported_api_formats": [
        "responses"
      ],
      "tool_description": "<string>"
    }
  ],
  "links": {
    "next": null
  },
  "total_count": 12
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
50
Maximum number of records to return (max 100). When both offset and limit are omitted, the full list is returned
Required range
: 
`` 1 <= x <= 100 ``
Example:
`50`
[](#parameter-api-format)
api_format
enum\<string\>
Only tools usable on this API format
Available options
:
`responses`
,
`chat-completions`
,
`anthropic-messages`
Example:
`"responses"`
#### Response

The server tool catalog
[](#response-data)
data
object\[\]
required
> **Show child attributes**
[](#response-links)
links
object
required

> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of tools
Example:
`12`
