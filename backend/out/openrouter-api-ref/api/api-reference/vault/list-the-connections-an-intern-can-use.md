List the connections an intern can use

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/vault/interns/{internId}/connections \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/vault/interns/{internId}/connections"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/vault/interns/{internId}/connections', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/vault/interns/{internId}/connections",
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

	url := "https://openrouter.ai/api/v1/vault/interns/{internId}/connections"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/vault/interns/{internId}/connections")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/vault/interns/{internId}/connections")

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
      "key": "github"
    },
    {
      "key": "linear"
    }
  ],
  "routing": {
    "agent_id": "intern_123",
    "custom_origins": [],
    "github": {
      "apps": [
        {
          "app_id": "71000003",
          "app_slug": "openrouter-interns",
          "installations": [
            {
              "account": "OpenRouterTeam",
              "account_type": "organization",
              "coverage": {
                "checked_at": "2026-10-27T19:30:00.000Z",
                "repository_count": 42,
                "selection": "all"
              },
              "credential_id": "cred_1",
              "holds_token": true,
              "is_enabled": true,
              "is_off_for_intern": false
            }
          ],
          "member_links": [
            {
              "holds_token": true,
              "login": "gfadlallah",
              "member_user_id": "user_1"
            }
          ],
          "scope": "workspace"
        }
      ],
      "tokens": []
    },
    "google": {
      "accounts": []
    },
    "host_rules": [
      {
        "holds_secret": false,
        "host": "api.openai.com",
        "secret_name": "openai_api_key"
      }
    ],
    "mcp_origins": [
      {
        "account_key": null,
        "holds_secret": true,
        "host": "mcp.linear.app",
        "injects": "bearer",
        "is_personal": false,
        "routes": [
          {
            "host": "mcp.linear.app",
            "path_prefix": null
          }
        ]
      }
    ],
    "read_at": "2026-10-27T20:00:00.000Z",
    "secrets": [
      {
        "created_at": "2026-09-15T10:00:00.000Z",
        "hosts": [
          "api.linear.app"
        ],
        "name": "linear_api_key",
        "scope": "workspace"
      }
    ],
    "slack": {
      "member_links": []
    }
  },
  "routing_text": "## Connections\n\n..."
}
```
GET
/
vault
/
interns
/
{internId}
/
connections
List the connections an intern can use

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/vault/interns/{internId}/connections \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/vault/interns/{internId}/connections"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/vault/interns/{internId}/connections', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/vault/interns/{internId}/connections",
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

	url := "https://openrouter.ai/api/v1/vault/interns/{internId}/connections"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/vault/interns/{internId}/connections")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/vault/interns/{internId}/connections")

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
      "key": "github"
    },
    {
      "key": "linear"
    }
  ],
  "routing": {
    "agent_id": "intern_123",
    "custom_origins": [],
    "github": {
      "apps": [
        {
          "app_id": "71000003",
          "app_slug": "openrouter-interns",
          "installations": [
            {
              "account": "OpenRouterTeam",
              "account_type": "organization",
              "coverage": {
                "checked_at": "2026-10-27T19:30:00.000Z",
                "repository_count": 42,
                "selection": "all"
              },
              "credential_id": "cred_1",
              "holds_token": true,
              "is_enabled": true,
              "is_off_for_intern": false
            }
          ],
          "member_links": [
            {
              "holds_token": true,
              "login": "gfadlallah",
              "member_user_id": "user_1"
            }
          ],
          "scope": "workspace"
        }
      ],
      "tokens": []
    },
    "google": {
      "accounts": []
    },
    "host_rules": [
      {
        "holds_secret": false,
        "host": "api.openai.com",
        "secret_name": "openai_api_key"
      }
    ],
    "mcp_origins": [
      {
        "account_key": null,
        "holds_secret": true,
        "host": "mcp.linear.app",
        "injects": "bearer",
        "is_personal": false,
        "routes": [
          {
            "host": "mcp.linear.app",
            "path_prefix": null
          }
        ]
      }
    ],
    "read_at": "2026-10-27T20:00:00.000Z",
    "secrets": [
      {
        "created_at": "2026-09-15T10:00:00.000Z",
        "hosts": [
          "api.linear.app"
        ],
        "name": "linear_api_key",
        "scope": "workspace"
      }
    ],
    "slack": {
      "member_links": []
    }
  },
  "routing_text": "## Connections\n\n..."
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
[](#parameter-intern-id)
internId
string\<uuid\>
required

UUID of an intern in the workspace selected by the API key.
Example:
`"7c9e6679-7425-40de-944b-e07fc1f90ae7"`
#### Response

The connections the intern can use.
[](#response-data)
data
object\[\]
required
> **Show child attributes**
[](#response-routing-one-of-0)
routing
object | null
required

The intern's routing table, for the intern's own key only; null for any other caller or when the vault could not build it in time. The keys still list.
> **Show child attributes**
[](#response-routing-text-one-of-0)
routing_text
string | null
required

The routing table as the plain lines the intern reads in its instructions' Connections section, or a notice that it could not be read; null for a caller other than the intern.
