Update a SCIM group policy assignment

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
  "moderation": null
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}"

payload = {
    "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
    "moderation": None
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
  body: JSON.stringify({budget: '6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f', moderation: null})
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'budget' => '6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f',
    'moderation' => null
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}"

	payload := strings.NewReader("{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
    "model_availability": null,
    "moderation": null,
    "rate_limit": null,
    "scim_group_id": "2b3c4d5e-6f7a-4b8c-9d0e-1f2a3b4c5d6e",
    "scim_group_mapping_id": "3c4d5e6f-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
    "workspace_id": "1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d"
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
PATCH
/
guardrails
/
policies
/
assignments
/
scim-groups
/
{mapping_id}
Update a SCIM group policy assignment

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
  "moderation": null
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}"

payload = {
    "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
    "moderation": None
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
  body: JSON.stringify({budget: '6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f', moderation: null})
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'budget' => '6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f',
    'moderation' => null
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}"

	payload := strings.NewReader("{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/assignments/scim-groups/{mapping_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"budget\": \"6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f\",\n  \"moderation\": null\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",
    "model_availability": null,
    "moderation": null,
    "rate_limit": null,
    "scim_group_id": "2b3c4d5e-6f7a-4b8c-9d0e-1f2a3b4c5d6e",
    "scim_group_mapping_id": "3c4d5e6f-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
    "workspace_id": "1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d"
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

#### Authorizations
[](#authorization-authorization)
Authorization
string
header
required

API key as bearer token in Authorization header
#### Path Parameters
[](#parameter-mapping-id)
mapping_id
string\<uuid\>
required

#### Body
application/json

Merges per policy type: a policy ID attaches that policy, `null` removes the type, and an omitted type is unchanged; an unknown type is rejected. Every type is validated before any is written.
[](#body-budget-one-of-0)
budget
string\<uuid\> | null
[](#body-model-availability-one-of-0)
model_availability
string\<uuid\> | null
[](#body-moderation-one-of-0)
moderation
string\<uuid\> | null
[](#body-rate-limit-one-of-0)
rate_limit
string\<uuid\> | null
#### Response

Updated policy assignment
[](#response-data)
data
object
required
Guardrail policy attached to a SCIM group mapping for each policy type, or `null` when none. Members receive the group policy unless they have a manual assignment or opted out; when a member is in several mapped groups, the most restrictive policy of each type applies, and when policies cannot be ranked against each other (for example, a daily and a monthly budget), the policy from the newest mapping applies. `rate_limit` is `null` unless capacity policies are enabled for the account (Enterprise-only feature with a custom plan).
> **Show child attributes**
Example:

```json
{  "budget": "6f1c2d3e-4b5a-4c7d-8e9f-0a1b2c3d4e5f",  "model_availability": null,  "moderation": null,  "rate_limit": null,  "scim_group_id": "2b3c4d5e-6f7a-4b8c-9d0e-1f2a3b4c5d6e",  "scim_group_mapping_id": "3c4d5e6f-7a8b-4c9d-8e0f-1a2b3c4d5e6f",  "workspace_id": "1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d"}
```
