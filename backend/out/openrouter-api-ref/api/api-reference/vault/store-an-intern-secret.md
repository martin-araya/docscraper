Store an intern secret

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "hosts": [
    "api.github.com"
  ],
  "value": "ghp_exampleTokenValue"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}"

payload = {
    "hosts": ["api.github.com"],
    "value": "ghp_exampleTokenValue"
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
  body: JSON.stringify({hosts: ['api.github.com'], value: 'ghp_exampleTokenValue'})
};

fetch('https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'hosts' => [
        'api.github.com'
    ],
    'value' => 'ghp_exampleTokenValue'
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

	url := "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}"

	payload := strings.NewReader("{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "created_at": "2026-09-15T17:44:00.000Z",
    "fingerprint": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
    "hosts": [
      "api.github.com"
    ],
    "name": "github_token"
  }
}
```
PUT
/
vault
/
interns
/
{internId}
/
secrets
/
{name}
Store an intern secret

```bash
curl --request PUT \
  --url https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "hosts": [
    "api.github.com"
  ],
  "value": "ghp_exampleTokenValue"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}"

payload = {
    "hosts": ["api.github.com"],
    "value": "ghp_exampleTokenValue"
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
  body: JSON.stringify({hosts: ['api.github.com'], value: 'ghp_exampleTokenValue'})
};

fetch('https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PUT",
  CURLOPT_POSTFIELDS => json_encode([
    'hosts' => [
        'api.github.com'
    ],
    'value' => 'ghp_exampleTokenValue'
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

	url := "https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}"

	payload := strings.NewReader("{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}")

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
HttpResponse<String> response = Unirest.put("https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/vault/interns/{internId}/secrets/{name}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Put.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"hosts\": [\n    \"api.github.com\"\n  ],\n  \"value\": \"ghp_exampleTokenValue\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "created_at": "2026-09-15T17:44:00.000Z",
    "fingerprint": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
    "hosts": [
      "api.github.com"
    ],
    "name": "github_token"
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
[](#parameter-intern-id)
internId
string\<uuid\>
required

UUID of an intern in the workspace selected by the API key.
Example:
`"7c9e6679-7425-40de-944b-e07fc1f90ae7"`
[](#parameter-name)
name
string
required
Secret name. Lowercase letters, digits and single underscores, starting with a letter and not ending with an underscore, 1 to 255 characters.
Required string length
: 
`` 1 - 255 ``
Pattern: 
`^(?!.*__)[a-z]([a-z0-9_]*[a-z0-9])?$`
Example:
`"github_token"`
#### Body
application/json

Secret value and the exact hostnames it may be released to.
[](#body-hosts)
hosts
string\[\]
required
Exact DNS hostnames the secret may be sent to, 1 to 100 entries. Each entry is lowercased and a trailing dot is removed, so `API.Example.com.` is stored as `api.example.com`. Schemes, ports, paths, wildcards and empty values are rejected. Duplicates after normalization are collapsed. Matching is exact: a secret bound to `api.example.com` is never released to `example.com` or any other hostname.
Required array length
: 
`` 1 - 100 ``
 elements
Maximum string length
: 
`254`
[](#body-value)
value
string
required
Secret value, 1 to 65536 characters; a header-set credential (a JSON object of header name to value) may run to 985721 characters. It is encrypted at rest and never returned.
Required string length
: 
`` 1 - 985721 ``
#### Response

Metadata for the stored secret.
Metadata for the stored secret.
[](#response-data)
data
object
required
Metadata for one stored secret. The secret value is never returned. `fingerprint` is an HMAC-SHA-256 of the value keyed with that vault's own data key, so it is comparable only within one vault: equal fingerprints in one vault mean equal values, and rewriting the same value keeps its fingerprint. The same value stored in two vaults (for example a workspace secret and its intern copy) carries different fingerprints, so comparing fingerprints across vaults cannot show that a copy matches or that a rotation propagated. `hosts` and `fingerprint` are `null` only for legacy rows written before host binding was required; storing the secret again assigns hosts.
> **Show child attributes**
Example:

```json
{  "created_at": "2026-09-15T17:44:00.000Z",  "fingerprint": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",  "hosts": ["api.github.com"],  "name": "github_token"}
```
