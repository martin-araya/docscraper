Update a workspace

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/workspaces/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "Updated Workspace",
  "slug": "updated-workspace"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/workspaces/{id}"

payload = {
    "name": "Updated Workspace",
    "slug": "updated-workspace"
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
  body: JSON.stringify({name: 'Updated Workspace', slug: 'updated-workspace'})
};

fetch('https://openrouter.ai/api/v1/workspaces/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/workspaces/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => 'Updated Workspace',
    'slug' => 'updated-workspace'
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

	url := "https://openrouter.ai/api/v1/workspaces/{id}"

	payload := strings.NewReader("{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/workspaces/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/workspaces/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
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
    "name": "Updated Workspace",
    "slug": "updated-workspace",
    "updated_at": "2025-08-25T10:00:00Z"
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
PATCH
/
workspaces
/
{id}
Update a workspace

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/workspaces/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "Updated Workspace",
  "slug": "updated-workspace"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/workspaces/{id}"

payload = {
    "name": "Updated Workspace",
    "slug": "updated-workspace"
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
  body: JSON.stringify({name: 'Updated Workspace', slug: 'updated-workspace'})
};

fetch('https://openrouter.ai/api/v1/workspaces/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/workspaces/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => 'Updated Workspace',
    'slug' => 'updated-workspace'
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

	url := "https://openrouter.ai/api/v1/workspaces/{id}"

	payload := strings.NewReader("{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/workspaces/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/workspaces/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"Updated Workspace\",\n  \"slug\": \"updated-workspace\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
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
    "name": "Updated Workspace",
    "slug": "updated-workspace",
    "updated_at": "2025-08-25T10:00:00Z"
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
string
required

The workspace ID (UUID) or slug
Minimum string length
: 
`1`
Example:
`"production"`
#### Body
application/json
[](#body-default-image-model-one-of-0)
default_image_model
string | null

Default image model for this workspace
Example:
`"openai/dall-e-3"`
[](#body-default-provider-sort-one-of-0)
default_provider_sort
string | null
Default provider sort preference (price, throughput, latency, exacto)
Example:
`"price"`
[](#body-default-text-model-one-of-0)
default_text_model
string | null
Default text model for this workspace
Example:
`"openai/gpt-4o"`
[](#body-description-one-of-0)
description
string | null
New description for the workspace
Maximum string length
: 
`500`
Example:
`` "Updated description" ``
[](#body-disabled-server-tools-one-of-0)
disabled_server_tools
enum\<string\>\[\] | null
OpenRouter server tools that requests in this workspace may not invoke. Requests naming a disabled tool are rejected with 403. An empty array or null clears the list.
Available options
:
`openrouter:advisor`
,
`openrouter:apply_patch`
,
`openrouter:bash`
,
`openrouter:datetime`
,
`openrouter:fusion`
,
`openrouter:image_generation`
,
`openrouter:mcp`
,
`openrouter:experimental__search_models`
,
`openrouter:shell`
,
`openrouter:subagent`
,
`openrouter:tool_search`
,
`openrouter:web_fetch`
,
`openrouter:web_search`
Example:
```json
["openrouter:web_search", "openrouter:bash"]
```
[](#body-io-logging-api-key-ids-one-of-0)
io_logging_api_key_ids
integer\[\] | null

Optional array of API key IDs to filter I/O logging. Read-only for management keys: any value other than the stored one returns 403. Change it in the OpenRouter dashboard.
Example:
`null`
[](#body-io-logging-sampling-rate)
io_logging_sampling_rate
number\<double\>
Sampling rate for I/O logging (0.0001-1). Read-only for management keys: any value other than the stored one returns 403. Change it in the OpenRouter dashboard.
Example:
`1`
[](#body-is-data-discount-logging-enabled)
is_data_discount_logging_enabled
boolean
Whether data discount logging is enabled. Read-only for management keys: any value other than the stored one returns 403. Change it in the OpenRouter dashboard.
Example:
`false`
[](#body-is-observability-broadcast-enabled)
is_observability_broadcast_enabled
boolean
Whether broadcast is enabled
Example:
`false`
[](#body-is-observability-io-logging-enabled)
is_observability_io_logging_enabled
boolean
Whether private logging is enabled. Read-only for management keys: any value other than the stored one returns 403. Change it in the OpenRouter dashboard.
Example:
`false`
[](#body-name)
name
string
New name for the workspace
Required string length
: 
`` 1 - 100 ``
Example:
`` "Updated Workspace" ``
[](#body-slug)
slug
string
New URL-friendly slug (lowercase alphanumeric segments separated by single hyphens, no leading/trailing hyphens)
Required string length
: 
`` 1 - 50 ``
Pattern: 
`^[a-z0-9]+(?:-[a-z0-9]+)*$`
Example:
`"updated-workspace"`
#### Response

Workspace updated successfully
[](#response-data)
data
object
required
The updated workspace
> **Show child attributes**
Example:

```json
{  "created_at": "2025-08-24T10:30:00Z",  "created_by": "user_abc123",  "default_guardrail_id": "595d5849-7e86-51fd-a7c0-705c34e4afff",  "default_image_model": "openai/dall-e-3",  "default_provider_sort": "price",  "default_text_model": "openai/gpt-4o",  "description": "Production environment workspace",  "disabled_server_tools": null,  "id": "550e8400-e29b-41d4-a716-446655440000",  "include_byok_in_budgets": false,  "io_logging_api_key_ids": null,  "io_logging_sampling_rate": 1,  "is_data_discount_logging_enabled": true,  "is_observability_broadcast_enabled": false,  "is_observability_io_logging_enabled": false,  "name": "Production",  "slug": "production",  "updated_at": "2025-08-24T15:45:00Z"}
```
