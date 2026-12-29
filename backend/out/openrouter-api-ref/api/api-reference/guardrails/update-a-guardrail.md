Update a guardrail

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/guardrails/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "description": "Updated description",
  "limit_usd": 75,
  "name": "Updated Guardrail Name",
  "reset_interval": "weekly"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/{id}"

payload = {
    "description": "Updated description",
    "limit_usd": 75,
    "name": "Updated Guardrail Name",
    "reset_interval": "weekly"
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
  body: JSON.stringify({
    description: 'Updated description',
    limit_usd: 75,
    name: 'Updated Guardrail Name',
    reset_interval: 'weekly'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'description' => 'Updated description',
    'limit_usd' => 75,
    'name' => 'Updated Guardrail Name',
    'reset_interval' => 'weekly'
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

	url := "https://openrouter.ai/api/v1/guardrails/{id}"

	payload := strings.NewReader("{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/guardrails/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "allowed_models": null,
    "allowed_providers": [
      "openai"
    ],
    "created_at": "2025-08-24T10:30:00Z",
    "description": "Updated description",
    "enforce_zdr": null,
    "enforce_zdr_anthropic": true,
    "enforce_zdr_google": true,
    "enforce_zdr_openai": true,
    "enforce_zdr_other": true,
    "enforce_zdr_xai": true,
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "ignored_models": null,
    "ignored_providers": null,
    "include_byok_in_budgets": true,
    "limit_usd": 75,
    "name": "Updated Guardrail Name",
    "reset_interval": "weekly",
    "updated_at": "2025-08-24T16:00:00Z",
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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
{id}
Update a guardrail

```bash
curl --request PATCH \
  --url https://openrouter.ai/api/v1/guardrails/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "description": "Updated description",
  "limit_usd": 75,
  "name": "Updated Guardrail Name",
  "reset_interval": "weekly"
}
'
```

```python
import requests

url = "https://openrouter.ai/api/v1/guardrails/{id}"

payload = {
    "description": "Updated description",
    "limit_usd": 75,
    "name": "Updated Guardrail Name",
    "reset_interval": "weekly"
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
  body: JSON.stringify({
    description: 'Updated description',
    limit_usd: 75,
    name: 'Updated Guardrail Name',
    reset_interval: 'weekly'
  })
};

fetch('https://openrouter.ai/api/v1/guardrails/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/guardrails/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'description' => 'Updated description',
    'limit_usd' => 75,
    'name' => 'Updated Guardrail Name',
    'reset_interval' => 'weekly'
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

	url := "https://openrouter.ai/api/v1/guardrails/{id}"

	payload := strings.NewReader("{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}")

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
HttpResponse<String> response = Unirest.patch("https://openrouter.ai/api/v1/guardrails/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/guardrails/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"description\": \"Updated description\",\n  \"limit_usd\": 75,\n  \"name\": \"Updated Guardrail Name\",\n  \"reset_interval\": \"weekly\"\n}"

response = http.request(request)
puts response.read_body
```

```json
{
  "data": {
    "allowed_models": null,
    "allowed_providers": [
      "openai"
    ],
    "created_at": "2025-08-24T10:30:00Z",
    "description": "Updated description",
    "enforce_zdr": null,
    "enforce_zdr_anthropic": true,
    "enforce_zdr_google": true,
    "enforce_zdr_openai": true,
    "enforce_zdr_other": true,
    "enforce_zdr_xai": true,
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "ignored_models": null,
    "ignored_providers": null,
    "include_byok_in_budgets": true,
    "limit_usd": 75,
    "name": "Updated Guardrail Name",
    "reset_interval": "weekly",
    "updated_at": "2025-08-24T16:00:00Z",
    "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"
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

The unique identifier of the guardrail to update
Example:
`"550e8400-e29b-41d4-a716-446655440000"`
#### Body
application/json
[](#body-allow-provisional-providers-one-of-0)
allow_provisional_providers
boolean | null

Whether requests may use provisional providers, whose security practices have not been reviewed by OpenRouter. false excludes them. true and null never override an account that excludes them. Inherits the account setting when not provided.
Example:
`false`
[](#body-allow-safety-retention-google-one-of-0)
allow_safety_retention_google
boolean | null
Whether ZDR-only requests to google/\* models may also use Safety Retention endpoints, which may retain prompts and responses from any request, only to prevent abuse, and do not use them for training. false allows only ZDR endpoints. A guardrail can only be more restrictive than the account setting. Inherits the account setting when not provided.
Example:
`false`
[](#body-allow-safety-retention-openai-one-of-0)
allow_safety_retention_openai
boolean | null
Whether ZDR-only requests to openai/\* models may also use Safety Retention endpoints, which may retain prompts and responses from any request, only to prevent abuse, and do not use them for training. false allows only ZDR endpoints. Applies only while OpenAI ZDR is on for the account or this guardrail; otherwise allow\_safety\_retention\_other applies. Follows allow\_safety\_retention\_other when null; on update, null clears a saved choice and omitting the field leaves it unchanged. While the account enforces ZDR for OpenAI or for other models, a guardrail can only be more restrictive than that account setting.
Example:
`false`
[](#body-allow-safety-retention-other-one-of-0)
allow_safety_retention_other
boolean | null
Whether ZDR-only requests to models outside the named providers (for example open-weight models on Vertex) may also use Safety Retention endpoints, which may retain prompts and responses from any request, only to prevent abuse, and do not use them for training. false allows only ZDR endpoints. A guardrail can only be more restrictive than the account setting. Inherits the account setting when not provided.
Example:
`false`
[](#body-allowed-data-regions-one-of-0)
allowed_data_regions
enum\<string\>\[\] | null
Data regions through which requests governed by this guardrail must arrive. `global` is [https://openrouter.ai](https://openrouter.ai/), `europe` is [https://eu.openrouter.ai](https://eu.openrouter.ai/), and `us` is [https://us.openrouter.ai](https://us.openrouter.ai/). Requests arriving through any other region are rejected. `null` leaves the ingress region unrestricted. When several guardrails apply (workspace default, member, API key), the effective regions are the intersection of every non-null value. An empty array is rejected.
Minimum array length
: 
`1`
An OpenRouter data region: `global` ([https://openrouter.ai](https://openrouter.ai/)), `europe` ([https://eu.openrouter.ai](https://eu.openrouter.ai/)), or `us` ([https://us.openrouter.ai](https://us.openrouter.ai/))
Available options
:
`global`
,
`europe`
,
`us`
Example:
```json
["europe"]
```
[](#body-allowed-models-one-of-0)
allowed_models
string\[\] | null

Array of model identifiers (slug or canonical\_slug accepted)
Minimum array length
: 
`1`
Example:
```json
["openai/gpt-5.2"]
```
[](#body-allowed-providers-one-of-0)
allowed_providers
string\[\] | null

New list of allowed provider IDs
Minimum array length
: 
`1`
Example:
```json
["openai", "anthropic", "deepseek"]
```
[](#body-content-filter-builtins-one-of-0)
content_filter_builtins
object\[\] | null

Builtin content filters to apply. Set to null to remove. Every builtin slug supports "block", "redact", and the detect-only "flag" action.
> **Show child attributes**
Example:

```json
[  {    "action": "block",    "slug": "regex-prompt-injection"  }]
```
[](#body-content-filters-one-of-0)
content_filters
object\[\] | null

Custom regex content filters to apply. Set to null to remove.
> **Show child attributes**
Example:

`null`
[](#body-description-one-of-0)
description
string | null
New description for the guardrail
Maximum string length
: 
`1000`
Example:
`` "Updated description" ``
[](#body-enable-free-model-publication-one-of-0)
enable_free_model_publication
boolean | null
Whether this guardrail allows free endpoints that publish prompts.
Example:
`false`
[](#body-enable-free-model-training-one-of-0)
enable_free_model_training
boolean | null
Whether this guardrail allows free endpoints that train on request data.
Example:
`true`
[](#body-enable-paid-model-training-one-of-0)
enable_paid_model_training
boolean | null
Whether this guardrail allows paid endpoints that train on request data.
Example:
`true`
[](#body-enforce-first-party-harness-models-one-of-0)
enforce_first_party_harness_models
boolean | null
Whether coding harnesses list only their vendor's own models: Codex lists OpenAI models and Claude Code and Claude Desktop list Anthropic models. Affects only the model list those harnesses request from GET /models; a model the client names directly is still routed. Any true across the workspace default, member, and API key guardrails applies.
Example:
`true`
[](#body-enforce-zdr-one-of-0)
enforce_zdr
boolean | null
deprecated
Deprecated. Use enforce\_zdr\_anthropic, enforce\_zdr\_openai, enforce\_zdr\_google, enforce\_zdr\_xai, and enforce\_zdr\_other instead. When provided, its value is copied into any of those per-provider fields that are not explicitly specified on the request.
Example:
`true`
[](#body-enforce-zdr-anthropic-one-of-0)
enforce_zdr_anthropic
boolean | null
Whether to enforce zero data retention for Anthropic models. Falls back to enforce\_zdr when not provided.
Example:
`true`
[](#body-enforce-zdr-google-one-of-0)
enforce_zdr_google
boolean | null
Whether to enforce zero data retention for Google models. Falls back to enforce\_zdr when not provided.
Example:
`true`
[](#body-enforce-zdr-openai-one-of-0)
enforce_zdr_openai
boolean | null
Whether to enforce zero data retention for OpenAI models. Falls back to enforce\_zdr when not provided.
Example:
`true`
[](#body-enforce-zdr-other-one-of-0)
enforce_zdr_other
boolean | null
Whether to enforce zero data retention for models that are not from Anthropic, OpenAI, Google, or xAI. Falls back to enforce\_zdr when not provided.
Example:
`true`
[](#body-enforce-zdr-xai-one-of-0)
enforce_zdr_xai
boolean | null
Whether to enforce zero data retention for xAI models. Falls back to enforce\_zdr when not provided.
Example:
`true`
[](#body-ignored-models-one-of-0)
ignored_models
string\[\] | null
Array of model identifiers to exclude from routing (slug or canonical\_slug accepted)
Minimum array length
: 
`1`
Example:
```json
["openai/gpt-4o-mini"]
```
[](#body-ignored-providers-one-of-0)
ignored_providers
string\[\] | null

List of provider IDs to exclude from routing
Minimum array length
: 
`1`
Example:
```json
["azure"]
```
[](#body-include-byok-in-budgets)
include_byok_in_budgets
boolean

Whether BYOK (bring-your-own-key) inference spend counts toward this guardrail's limit\_usd, in addition to OpenRouter credit spend. Omit to leave unchanged.
Example:
`true`
[](#body-limit-usd-one-of-0)
limit_usd
number\<double\> | null
New spending limit in USD
Example:
`75`
[](#body-name)
name
string
New name for the guardrail
Required string length
: 
`` 1 - 200 ``
Example:
`` "Updated Guardrail Name" ``
[](#body-reset-interval-one-of-0)
reset_interval
enum\<string\> | null
Interval at which the limit resets (daily, weekly, monthly)
Available options
:
`daily`
,
`weekly`
,
`monthly`
,
`null`
Example:
`"monthly"`
#### Response

Guardrail updated successfully
[](#response-data)
data
object
required
The updated guardrail
> **Show child attributes**
Example:

```json
{  "allowed_data_regions": null,  "allowed_models": null,  "allowed_providers": ["openai", "anthropic", "google"],  "content_filter_builtins": [    {      "action": "redact",      "label": "[EMAIL]",      "slug": "email"    }  ],  "content_filters": null,  "created_at": "2025-08-24T10:30:00Z",  "description": "Guardrail for production environment",  "enable_free_model_publication": false,  "enable_free_model_training": true,  "enable_paid_model_training": true,  "enforce_zdr": null,  "enforce_zdr_anthropic": true,  "enforce_zdr_google": false,  "enforce_zdr_openai": true,  "enforce_zdr_other": false,  "enforce_zdr_xai": false,  "id": "550e8400-e29b-41d4-a716-446655440000",  "ignored_models": null,  "ignored_providers": null,  "include_byok_in_budgets": false,  "limit_usd": 100,  "name": "Production Guardrail",  "reset_interval": "monthly",  "updated_at": "2025-08-24T15:45:00Z",  "workspace_id": "0df9e665-d932-5740-b2c7-b52af166bc11"}
```
