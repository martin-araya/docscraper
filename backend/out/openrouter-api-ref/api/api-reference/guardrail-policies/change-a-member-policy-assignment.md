Change a member policy assignment

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "assigned": true,
  "expected_assignment": {
    "opted_out": false,
    "policy_ids": [],
    "workspace_default_policy_ids": [
      "2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90"
    ]
  },
  "policy_id": "550e8400-e29b-41d4-a716-446655440000",
  "policy_type": "budget",
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}"

payload = {
    "assigned": True,
    "expected_assignment": {
        "opted_out": False,
        "policy_ids": [],
        "workspace_default_policy_ids": ["2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90"]
    },
    "policy_id": "550e8400-e29b-41d4-a716-446655440000",
    "policy_type": "budget",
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
    assigned: true,
    expected_assignment: {
      opted_out: false,
      policy_ids: [],
      workspace_default_policy_ids: ['2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90']
    },
    policy_id: '550e8400-e29b-41d4-a716-446655440000',
    policy_type: 'budget',
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'assigned' => true,
    'expected_assignment' => [
        'opted_out' => false,
        'policy_ids' => [

        ],
        'workspace_default_policy_ids' => [
                '2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90'
        ]
    ],
    'policy_id' => '550e8400-e29b-41d4-a716-446655440000',
    'policy_type' => 'budget',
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}"

	payload := strings.NewReader("{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": true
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
assignments
/
members
/
{member_id}
Change a member policy assignment

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "assigned": true,
  "expected_assignment": {
    "opted_out": false,
    "policy_ids": [],
    "workspace_default_policy_ids": [
      "2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90"
    ]
  },
  "policy_id": "550e8400-e29b-41d4-a716-446655440000",
  "policy_type": "budget",
  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}"

payload = {
    "assigned": True,
    "expected_assignment": {
        "opted_out": False,
        "policy_ids": [],
        "workspace_default_policy_ids": ["2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90"]
    },
    "policy_id": "550e8400-e29b-41d4-a716-446655440000",
    "policy_type": "budget",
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
    assigned: true,
    expected_assignment: {
      opted_out: false,
      policy_ids: [],
      workspace_default_policy_ids: ['2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90']
    },
    policy_id: '550e8400-e29b-41d4-a716-446655440000',
    policy_type: 'budget',
    workspace_id: '0df9e665-d932-5740-b2c7-b52af166bc11'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'assigned' => true,
    'expected_assignment' => [
        'opted_out' => false,
        'policy_ids' => [

        ],
        'workspace_default_policy_ids' => [
                '2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90'
        ]
    ],
    'policy_id' => '550e8400-e29b-41d4-a716-446655440000',
    'policy_type' => 'budget',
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

	url := "https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}"

	payload := strings.NewReader("{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/policies/assignments/members/{member_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"assigned\": true,\n  \"expected_assignment\": {\n    \"opted_out\": false,\n    \"policy_ids\": [],\n    \"workspace_default_policy_ids\": [\n      \"2c6f1a4e-0b7d-4e59-9a61-3f8d2e7c1b90\"\n    ]\n  },\n  \"policy_id\": \"550e8400-e29b-41d4-a716-446655440000\",\n  \"policy_type\": \"budget\",\n  \"workspace_id\": \"0df9e665-d932-5740-b2c7-b52af166bc11\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": true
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
[](#parameter-member-id)
member_id
string
required

Organization member user ID
Minimum string length
: 
`1`
Example:
`"user_2abcDEFghiJKLmnoPQRstu"`
#### Body
application/json
[](#body-assigned)
assigned
boolean
required

`true` assigns the policy to the subject, `false` removes it
Example:
`true`
[](#body-expected-assignment)
expected_assignment
object
required
The assignment state last read for the subject. The request fails with 409 if it changed since.
> **Show child attributes**
[](#body-policy-id)
policy_id
string\<uuid\>
required

Policy ID
Example:
`"550e8400-e29b-41d4-a716-446655440000"`
[](#body-policy-type)
policy_type
enum\<string\>
required
Policy type the assignment is read or changed for. `rate_limit` is an Enterprise private beta feature and requires an organization-scoped management key and an explicit `workspace_id`.
Available options
:
`budget`
,
`model_availability`
,
`moderation`
,
`rate_limit`
Example:
`"budget"`
[](#body-workspace-id)
workspace_id
string\<uuid\>
Workspace the policy belongs to. Required for an organization management key; a workspace-scoped key defaults to its own workspace and gets 403 for any other.
Example:
`"0df9e665-d932-5740-b2c7-b52af166bc11"`
#### Response

Assignment changed
[](#response-data)
data
boolean
required
Whether the assignment changed
Example:
`true`
