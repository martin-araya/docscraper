List workspaces

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/workspaces \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/workspaces"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/workspaces', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/workspaces",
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

	url := "https://openrouter.ai/api/v1/workspaces"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/workspaces")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/workspaces")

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
      "created_at": "2025-08-24T10:30:00Z",
      "created_by": "user_abc123",
      "default_guardrail_id": "595d5849-7e86-51fd-a7c0-705c34e4afff",
      "default_image_model": "openai/dall-e-3",
      "default_provider_sort": "price",
      "default_text_model": "openai/gpt-4o",
      "description": "Production environment workspace",
      "disabled_server_tools": null,
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "include_byok_in_budgets": false,
      "io_logging_api_key_ids": null,
      "io_logging_sampling_rate": 1,
      "is_data_discount_logging_enabled": true,
      "is_observability_broadcast_enabled": false,
      "is_observability_io_logging_enabled": false,
      "name": "Production",
      "slug": "production",
      "updated_at": "2025-08-24T15:45:00Z"
    }
  ],
  "total_count": 1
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
GET
/
workspaces
List workspaces

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/workspaces \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/workspaces"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/workspaces', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/workspaces",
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

	url := "https://openrouter.ai/api/v1/workspaces"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/workspaces")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/workspaces")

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
      "created_at": "2025-08-24T10:30:00Z",
      "created_by": "user_abc123",
      "default_guardrail_id": "595d5849-7e86-51fd-a7c0-705c34e4afff",
      "default_image_model": "openai/dall-e-3",
      "default_provider_sort": "price",
      "default_text_model": "openai/gpt-4o",
      "description": "Production environment workspace",
      "disabled_server_tools": null,
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "include_byok_in_budgets": false,
      "io_logging_api_key_ids": null,
      "io_logging_sampling_rate": 1,
      "is_data_discount_logging_enabled": true,
      "is_observability_broadcast_enabled": false,
      "is_observability_io_logging_enabled": false,
      "name": "Production",
      "slug": "production",
      "updated_at": "2025-08-24T15:45:00Z"
    }
  ],
  "total_count": 1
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

Number of records to skip for pagination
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
Maximum number of records to return (max 100)
Required range
: 
`` 1 <= x <= 100 ``
Example:
`50`
#### Response

List of workspaces
[](#response-data)
data
object\[\]
required
List of workspaces
> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of workspaces
Example:
`5`
