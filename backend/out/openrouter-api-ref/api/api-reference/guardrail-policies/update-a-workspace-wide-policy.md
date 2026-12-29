Update a workspace-wide policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/account/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "include_byok_in_budgets": false,
    "limit_usd": 200,
    "reset_interval": "monthly"
  },
  "name": "Engineering monthly budget",
  "policy_type": "budget",
  "workspace_ids": [
    "0df9e665-d932-5740-b2c7-b52af166bc11"
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/account/{id}"

payload = {
    "config": {
        "include_byok_in_budgets": False,
        "limit_usd": 200,
        "reset_interval": "monthly"
    },
    "name": "Engineering monthly budget",
    "policy_type": "budget",
    "workspace_ids": ["0df9e665-d932-5740-b2c7-b52af166bc11"]
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.put(url, json=payload, headers=headers)

print(response.text)
```

```javascript
const options = {
  method: 'PUT',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    config: {include_byok_in_budgets: false, limit_usd: 200, reset_interval: 'monthly'},
    name: 'Engineering monthly budget',
    policy_type: 'budget',
    workspace_ids: ['0df9e665-d932-5740-b2c7-b52af166bc11']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/account/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/account/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'include_byok_in_budgets' => false,
        'limit_usd' => 200,
        'reset_interval' => 'monthly'
    ],
    'name' => 'Engineering monthly budget',
    'policy_type' => 'budget',
    'workspace_ids' => [
        '0df9e665-d932-5740-b2c7-b52af166bc11'
    ]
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/account/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")

	req, _ := http.NewRequest("PUT", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/account/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/account/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "include_byok_in_budgets": false,
      "limit_usd": 200,
      "reset_interval": "monthly"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "is_default": true,
    "is_synced": true,
    "is_workspace_default_synced": true,
    "name": "Engineering monthly budget",
    "opted_out_workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ],
    "policy_type": "budget",
    "updated_at": "<string>",
    "workspace_count": 1,
    "workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ]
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
PUT
/
guardrails
/
policies
/
account
/
{id}
Update a workspace-wide policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/account/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "include_byok_in_budgets": false,
    "limit_usd": 200,
    "reset_interval": "monthly"
  },
  "name": "Engineering monthly budget",
  "policy_type": "budget",
  "workspace_ids": [
    "0df9e665-d932-5740-b2c7-b52af166bc11"
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/account/{id}"

payload = {
    "config": {
        "include_byok_in_budgets": False,
        "limit_usd": 200,
        "reset_interval": "monthly"
    },
    "name": "Engineering monthly budget",
    "policy_type": "budget",
    "workspace_ids": ["0df9e665-d932-5740-b2c7-b52af166bc11"]
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.put(url, json=payload, headers=headers)

print(response.text)
```

```javascript
const options = {
  method: 'PUT',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    config: {include_byok_in_budgets: false, limit_usd: 200, reset_interval: 'monthly'},
    name: 'Engineering monthly budget',
    policy_type: 'budget',
    workspace_ids: ['0df9e665-d932-5740-b2c7-b52af166bc11']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/account/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/account/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'include_byok_in_budgets' => false,
        'limit_usd' => 200,
        'reset_interval' => 'monthly'
    ],
    'name' => 'Engineering monthly budget',
    'policy_type' => 'budget',
    'workspace_ids' => [
        '0df9e665-d932-5740-b2c7-b52af166bc11'
    ]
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/account/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")

	req, _ := http.NewRequest("PUT", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/account/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/account/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"include_byok_in_budgets\": false,\n    \"limit_usd\": 200,\n    \"reset_interval\": \"monthly\"\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"policy_type\": \"budget\",\n  \"workspace_ids\": [\n    \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "include_byok_in_budgets": false,
      "limit_usd": 200,
      "reset_interval": "monthly"
    },
    "created_at": "2025-08-24T10:30:00Z",
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "is_default": true,
    "is_synced": true,
    "is_workspace_default_synced": true,
    "name": "Engineering monthly budget",
    "opted_out_workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ],
    "policy_type": "budget",
    "updated_at": "<string>",
    "workspace_count": 1,
    "workspace_ids": [
      "0df9e665-d932-5740-b2c7-b52af166bc11"
    ]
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
[](#parameter-id)
id
string\<uuid\>
required

Policy ID
Example:
`"550e8400-e29b-41d4-a716-446655440000"`
#### Body
application/json

[](#body-one-of-0-config)
config
object
required
> **Show child attributes**
Example:

```json
{  "include_byok_in_budgets": false,  "limit_usd": 200,  "reset_interval": "monthly"}
```
[](#body-one-of-0-name)
name
string
required

Policy name
Required string length
: 
`` 1 - 255 ``
Example:
`` "Engineering monthly budget" ``
[](#body-one-of-0-policy-type)
policy_type
enum\<string\>
required
Available options
:
`budget`
[](#body-one-of-0-floor-reassignment)
floor_reassignment
object
Move workspaces off this policy onto another workspace-wide policy in the same write
> **Show child attributes**
[](#body-one-of-0-is-default)
is_default
boolean

Cover every workspace in the account except `opted_out_workspace_ids`. On update, `false` on the current default unsets it.
[](#body-one-of-0-keep-previous-default-workspaces)
keep_previous_default_workspaces
boolean
Keep workspaces that inherited the replaced default on that policy. Cannot be combined with `released_floor_workspace_ids`.
[](#body-one-of-0-opted-out-workspace-ids)
opted_out_workspace_ids
string\<uuid\>\[\]
Workspaces left out of a default policy
Example:
```json
["0df9e665-d932-5740-b2c7-b52af166bc11"]
```
[](#body-one-of-0-released-floor-workspace-ids)
released_floor_workspace_ids
string\<uuid\>\[\]

Workspaces whose own workspace-wide policy of this type is dropped so they inherit this default
Example:
```json
["0df9e665-d932-5740-b2c7-b52af166bc11"]
```
[](#body-one-of-0-workspace-ids)
workspace_ids
string\<uuid\>\[\]

Workspaces the policy covers when it is not the default
Example:
```json
["0df9e665-d932-5740-b2c7-b52af166bc11"]
```

#### Response

Workspace-wide policy updated
[](#response-data)
data
object
required
> **Show child attributes**
