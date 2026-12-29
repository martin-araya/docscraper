Update a capacity policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/capacity/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "bucket_by": [
      "member",
      "model"
    ],
    "limits": [
      {
        "limit": 100000,
        "models": "all",
        "unit": "tokens"
      }
    ]
  },
  "name": "Engineering monthly budget",
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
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
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}"

payload = {
    "config": {
        "bucket_by": ["member", "model"],
        "limits": [
            {
                "limit": 100000,
                "models": "all",
                "unit": "tokens"
            }
        ]
    },
    "name": "Engineering monthly budget",
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"]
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
      bucket_by: ['member', 'model'],
      limits: [{limit: 100000, models: 'all', unit: 'tokens'}]
    },
    name: 'Engineering monthly budget',
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'bucket_by' => [
                'member',
                'model'
        ],
        'limits' => [
                [
                                'limit' => 100000,
                                'models' => 'all',
                                'unit' => 'tokens'
                ]
        ]
    ],
    'name' => 'Engineering monthly budget',
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11',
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "bucket_by": [
        "member",
        "model"
      ],
      "limits": [
        {
          "limit": 100000,
          "models": "all",
          "unit": "tokens"
        }
      ]
    },
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Engineering monthly budget",
    "policy_type": "rate_limit"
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
    "message": "Capacity policies are only available to Enterprise customers in the private beta."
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
capacity
/
{id}
Update a capacity policy

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/capacity/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "config": {
    "bucket_by": [
      "member",
      "model"
    ],
    "limits": [
      {
        "limit": 100000,
        "models": "all",
        "unit": "tokens"
      }
    ]
  },
  "name": "Engineering monthly budget",
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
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
  ]
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}"

payload = {
    "config": {
        "bucket_by": ["member", "model"],
        "limits": [
            {
                "limit": 100000,
                "models": "all",
                "unit": "tokens"
            }
        ]
    },
    "name": "Engineering monthly budget",
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11",
    "api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "is_workspace_default": True,
    "member_ids": ["user_2abcDEFghiJKLmnoPQRstu"],
    "opted_out_api_key_hashes": ["c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93"],
    "opted_out_member_ids": ["user_2abcDEFghiJKLmnoPQRstu"]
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
      bucket_by: ['member', 'model'],
      limits: [{limit: 100000, models: 'all', unit: 'tokens'}]
    },
    name: 'Engineering monthly budget',
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11',
    api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    is_workspace_default: true,
    member_ids: ['user_2abcDEFghiJKLmnoPQRstu'],
    opted_out_api_key_hashes: ['c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93'],
    opted_out_member_ids: ['user_2abcDEFghiJKLmnoPQRstu']
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'config' => [
        'bucket_by' => [
                'member',
                'model'
        ],
        'limits' => [
                [
                                'limit' => 100000,
                                'models' => 'all',
                                'unit' => 'tokens'
                ]
        ]
    ],
    'name' => 'Engineering monthly budget',
    'workspace_id' => '0df9e665-d932-5740-b2c7-b52af166bc11',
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}"

	payload := strings.NewReader("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/capacity/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"config\": {\n    \"bucket_by\": [\n      \"member\",\n      \"model\"\n    ],\n    \"limits\": [\n      {\n        \"limit\": 100000,\n        \"models\": \"all\",\n        \"unit\": \"tokens\"\n      }\n    ]\n  },\n  \"name\": \"Engineering monthly budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\",\n  \"api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"is_workspace_default\": true,\n  \"member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ],\n  \"opted_out_api_key_hashes\": [\n    \"c56454edb818d6b14bc0d61c46025f1450b0f4012d12304ab40aacb519fcbc93\"\n  ],\n  \"opted_out_member_ids\": [\n    \"user_2abcDEFghiJKLmnoPQRstu\"\n  ]\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "config": {
      "bucket_by": [
        "member",
        "model"
      ],
      "limits": [
        {
          "limit": 100000,
          "models": "all",
          "unit": "tokens"
        }
      ]
    },
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Engineering monthly budget",
    "policy_type": "rate_limit"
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
    "message": "Capacity policies are only available to Enterprise customers in the private beta."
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
{  "bucket_by": ["member", "model"],  "limits": [    {      "limit": 100000,      "models": "all",      "unit": "tokens"    }  ]}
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
[](#body-workspace-id)
workspace_id
string\<uuid\>
required
Workspace the capacity policy belongs to. Capacity policies require an organization-scoped management key.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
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

#### Response

capacity policy updated
[](#response-data)
data
object
required
> **Show child attributes**
