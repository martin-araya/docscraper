Update a model availability policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "allowed_models": [
      "openai/gpt-4o",
      "anthropic/claude-sonnet-4"
    ],
    "allowed_providers": [
      "openai",
      "anthropic"
    ],
    "enforce_zdr_anthropic": true,
    "enforce_zdr_openai": true
  },
  "name": "Engineering monthly budget",
  "api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "is_workspace_default": true,
  "member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "opted_out_api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "opted_out_member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}"

payload = {
    "config": {
        "allowed_models": ["openai/gpt-4o", "anthropic/claude-sonnet-4"],
        "allowed_providers": ["openai", "anthropic"],
        "enforce_zdr_anthropic": True,
        "enforce_zdr_openai": True
    },
    "name": "Engineering monthly budget",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
    config: {
      allowed_models: ['openai/gpt-4o', 'anthropic/claude-sonnet-4'],
      allowed_providers: ['openai', 'anthropic'],
      enforce_zdr_anthropic: true,
      enforce_zdr_openai: true
    },
    name: 'Engineering monthly budget',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'allowed_models' => [
                'openai/gpt-4o',
                'anthropic/claude-sonnet-4'
        ],
        'allowed_providers' => [
                'openai',
                'anthropic'
        ],
        'enforce_zdr_anthropic' => true,
        'enforce_zdr_openai' => true
    ],
    'name' => 'Engineering monthly budget',
    'api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'is_workspace_default' => true,
    'member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'opted_out_api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'opted_out_member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11'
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "allowed_models": [
        "openai/gpt-4o",
        "anthropic/claude-sonnet-4"
      ],
      "allowed_providers": [
        "openai",
        "anthropic"
      ],
      "enforce_zdr_anthropic": true,
      "enforce_zdr_openai": true
    },
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Engineering monthly budget",
    "policy_type": "model_availability"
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
model-availability
/
{id}
Update a model availability policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "allowed_models": [
      "openai/gpt-4o",
      "anthropic/claude-sonnet-4"
    ],
    "allowed_providers": [
      "openai",
      "anthropic"
    ],
    "enforce_zdr_anthropic": true,
    "enforce_zdr_openai": true
  },
  "name": "Engineering monthly budget",
  "api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "is_workspace_default": true,
  "member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "opted_out_api_key_hashes": [
    "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"
  ],
  "opted_out_member_ids": [
    "user_2abcDEFghiJKLmnoPQRstu"
  ],
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}"

payload = {
    "config": {
        "allowed_models": ["openai/gpt-4o", "anthropic/claude-sonnet-4"],
        "allowed_providers": ["openai", "anthropic"],
        "enforce_zdr_anthropic": True,
        "enforce_zdr_openai": True
    },
    "name": "Engineering monthly budget",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
    config: {
      allowed_models: ['openai/gpt-4o', 'anthropic/claude-sonnet-4'],
      allowed_providers: ['openai', 'anthropic'],
      enforce_zdr_anthropic: true,
      enforce_zdr_openai: true
    },
    name: 'Engineering monthly budget',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'allowed_models' => [
                'openai/gpt-4o',
                'anthropic/claude-sonnet-4'
        ],
        'allowed_providers' => [
                'openai',
                'anthropic'
        ],
        'enforce_zdr_anthropic' => true,
        'enforce_zdr_openai' => true
    ],
    'name' => 'Engineering monthly budget',
    'api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'is_workspace_default' => true,
    'member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'opted_out_api_key_hashes' => [
        'c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'
    ],
    'opted_out_member_ids' => [
        'user_2abcDEFghiJKLmnoPQRstu'
    ],
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11'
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/model-availability/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"allowed_models\": [\n      \"openai/gpt-4o\",\n      \"anthropic/claude-sonnet-4\"\n    ],\n    \"allowed_providers\": [\n      \"openai\",\n      \"anthropic\"\n    ],\n    \"enforce_zdr_anthropic\": true,\n    \"enforce_zdr_openai\": true\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "allowed_models": [
        "openai/gpt-4o",
        "anthropic/claude-sonnet-4"
      ],
      "allowed_providers": [
        "openai",
        "anthropic"
      ],
      "enforce_zdr_anthropic": true,
      "enforce_zdr_openai": true
    },
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Engineering monthly budget",
    "policy_type": "model_availability"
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
[](#body-config)
config
object
required

> **Show child attributes**
Example:

```json
{  "allowed_models": [    "openai/gpt-4o",    "anthropic/claude-sonnet-4"  ],  "allowed_providers": ["openai", "anthropic"],  "enforce_zdr_anthropic": true,  "enforce_zdr_openai": true}
```
[](#body-name)
name
string
required

Policy name
Required string length
: 
`` 1 - 255 ``
Example:
`` "Engineering monthly budget" ``
[](#body-api-key-hashes)
api_key_hashes
string\[\]
Complete new list of assigned API keys. Send together with `member_ids`, or omit both to keep the stored assignments.
Required string length
: 
`` 1 - 255 ``
Example:
```json
[  "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"]
```
[](#body-is-workspace-default)
is_workspace_default
boolean

Omit to keep the stored default status; `false` unsets the policy as the workspace default.
[](#body-member-ids)
member_ids
string\[\]
Complete new list of assigned members. Send together with `api_key_hashes`, or omit both to keep the stored assignments.
Required string length
: 
`` 1 - 255 ``
Example:
```json
["user_2abcDEFghiJKLmnoPQRstu"]
```
[](#body-opted-out-api-key-hashes)
opted_out_api_key_hashes
string\[\]

API key hashes
Required string length
: 
`` 1 - 255 ``
Example:
```json
[  "c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"]
```
[](#body-opted-out-member-ids)
opted_out_member_ids
string\[\]

Organization member user IDs
Required string length
: 
`` 1 - 255 ``
Example:
```json
["user_2abcDEFghiJKLmnoPQRstu"]
```
[](#body-workspace-id)
workspace_id
string\<uuid\>

Workspace the policy belongs to. Required for an organization management key; a workspace-scoped key defaults to its own workspace and gets 403 for any other.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
#### Response

model availability policy updated
[](#response-data)
data
object
required
> **Show child attributes**
