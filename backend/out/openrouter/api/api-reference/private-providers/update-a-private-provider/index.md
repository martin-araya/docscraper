Update a private provider

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/private-providers/{slug} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "base_url": "https://inference.example.com/v1",
  "display_name": "Acme"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-providers/{slug}"

payload = {
    "base_url": "https://inference.example.com/v1",
    "display_name": "Acme"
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
  body: JSON.stringify({base_url: 'https://inference.example.com/v1', display_name: 'Acme'})
};

fetch('https://openrouter.ai/api/v1/private-providers/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/private-providers/{slug}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'base_url' => 'https://inference.example.com/v1',
    'display_name' => 'Acme'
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

	url := "https://openrouter.ai/api/v1/private-providers/{slug}"

	payload := strings.NewReader("{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/private-providers/{slug}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-providers/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "base_url": "https://inference.example.com/v1",
    "created_at": "2026-10-06T12:00:00.000Z",
    "display_name": "Acme",
    "name": "Acme",
    "slug": "acme"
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
    "code": 429,
    "message": "Rate limit exceeded"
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
private-providers
/
{slug}
Update a private provider

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/private-providers/{slug} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "base_url": "https://inference.example.com/v1",
  "display_name": "Acme"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/private-providers/{slug}"

payload = {
    "base_url": "https://inference.example.com/v1",
    "display_name": "Acme"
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
  body: JSON.stringify({base_url: 'https://inference.example.com/v1', display_name: 'Acme'})
};

fetch('https://openrouter.ai/api/v1/private-providers/{slug}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/private-providers/{slug}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'base_url' => 'https://inference.example.com/v1',
    'display_name' => 'Acme'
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

	url := "https://openrouter.ai/api/v1/private-providers/{slug}"

	payload := strings.NewReader("{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/private-providers/{slug}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/private-providers/{slug}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"base_url\": \"https://inference.example.com/v1\",\n  \"display_name\": \"Acme\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "base_url": "https://inference.example.com/v1",
    "created_at": "2026-10-06T12:00:00.000Z",
    "display_name": "Acme",
    "name": "Acme",
    "slug": "acme"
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
    "code": 429,
    "message": "Rate limit exceeded"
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
[](#parameter-slug)
slug
string
required
Example:

`"acme"`
#### Body
application/json
[](#body-base-url)
base_url
string

HTTPS base URL of an OpenAI-compatible API, used by private endpoints under this provider that set no URL of their own. Without it, each endpoint must set its own. Private, internal, metadata and OpenRouter hosts are rejected.
Minimum string length
: 
`1`
Example:
`"https://inference.example.com/v1"`
[](#body-display-name)
display_name
string
Required string length
: 
`` 1 - 80 ``
Example:
`"Acme"`
#### Response

The updated provider
[](#response-data)
data
object
required
> **Show child attributes**
Example:

```json
{  "base_url": "https://inference.example.com/v1",  "created_at": "2026-10-06T12:00:00.000Z",  "display_name": "Acme",  "name": "Acme",  "slug": "acme"}
```
