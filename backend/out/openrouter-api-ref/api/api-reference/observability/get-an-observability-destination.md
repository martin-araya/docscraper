Get an observability destination

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/observability/destinations/{id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/observability/destinations/{id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/observability/destinations/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/observability/destinations/{id}",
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

	url := "https://openrouter.ai/api/v1/observability/destinations/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/observability/destinations/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/observability/destinations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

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
observability
/
destinations
/
{id}
Get an observability destination

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/observability/destinations/{id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/observability/destinations/{id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/observability/destinations/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/observability/destinations/{id}",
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

	url := "https://openrouter.ai/api/v1/observability/destinations/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/observability/destinations/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/observability/destinations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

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
#### Path Parameters
[](#parameter-id)
id
string\<uuid\>
required

The destination ID (UUID).
Example:
`"99999999-aaaa-bbbb-cccc-dddddddddddd"`
#### Response

The observability destination
[](#response-data)
data
object
required
The observability destination.
> **Show child attributes**
Example:

```json
{  "api_key_hashes": null,  "broadcast_generation_cost": false,  "broadcast_generation_cost_allocation": false,  "broadcast_generation_identity": false,  "broadcast_generation_request_context": false,  "config": {    "baseUrl": "https://us.cloud.langfuse.com",    "publicKey": "pk-l...EfGh",    "secretKey": "sk-l...AbCd"  },  "created_at": "2025-08-24T10:30:00Z",  "enabled": true,  "filter_rules": null,  "id": "99999999-aaaa-bbbb-cccc-dddddddddddd",  "name": "Production Langfuse",  "privacy_mode": false,  "regions": ["global"],  "sampling_rate": 1,  "type": "langfuse",  "updated_at": "2025-08-24T15:45:00Z",  "workspace_id": "550e8400-e29b-41d4-a716-446655440000"}
```
