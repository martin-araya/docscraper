List BYOK provider credentials

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/byok \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/byok"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/byok', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/byok",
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

	url := "https://openrouter.ai/api/v1/byok"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/byok")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/byok")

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
      "allowed_api_key_hashes": null,
      "allowed_models": null,
      "allowed_user_ids": null,
      "created_at": "2025-08-24T10:30:00Z",
      "declared_region": null,
      "declared_zdr": null,
      "disabled": false,
      "id": "11111111-2222-3333-4444-555555555555",
      "is_byok_only": false,
      "is_exclusive": false,
      "is_fallback": false,
      "is_required": false,
      "label": "sk-...AbCd",
      "name": "Production OpenAI Key",
      "provider": "openai",
      "sort_order": 0,
      "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
    }
  ],
  "total_count": 1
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
byok
List BYOK provider credentials

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/byok \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/byok"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/byok', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/byok",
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

	url := "https://openrouter.ai/api/v1/byok"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/byok")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/byok")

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
      "allowed_api_key_hashes": null,
      "allowed_models": null,
      "allowed_user_ids": null,
      "created_at": "2025-08-24T10:30:00Z",
      "declared_region": null,
      "declared_zdr": null,
      "disabled": false,
      "id": "11111111-2222-3333-4444-555555555555",
      "is_byok_only": false,
      "is_exclusive": false,
      "is_fallback": false,
      "is_required": false,
      "label": "sk-...AbCd",
      "name": "Production OpenAI Key",
      "provider": "openai",
      "sort_order": 0,
      "workspace_id": "550e8400-e29b-41d4-a716-446655440000"
    }
  ],
  "total_count": 1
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
#### Query Parameters
[](#parameter-one-of-0)
offset
integer | null
default:
0

Number of records to skip for pagination
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-limit)
limit
integer
default:
50
Maximum number of records to return (max 100)
Required range
: 
`` 1 <= x <= 100 ``
Example:
`50`
[](#parameter-workspace-id)
workspace_id
string\<uuid\>
Optional workspace ID to filter by. When omitted, a workspace-scoped management key uses its own workspace. An organization management key uses the account’s default workspace; if that default has been deleted, the request returns a 400 and you must pass `workspace_id` explicitly.
Example:
`"550e8400-e29b-41d4-a716-446655440000"`
[](#parameter-provider)
provider
enum\<string\>
Optional provider slug to filter by (e.g. `openai`, `anthropic`, `amazon-bedrock`).
Available options
:
`ai21`
,
`aion-labs`
,
`akashml`
,
`alibaba`
,
`amazon-bedrock`
,
`amazon-bedrock/claude-on-aws`
,
`amazon-nova`
,
`ambient`
,
`antdigital`
,
`anthropic`
,
`anthropic/2`
,
`anyscale`
,
`arcee-ai`
,
`assemblyai`
,
`atlas-cloud`
,
`avian`
,
`azure`
,
`baidu`
,
`baseten`
,
`black-forest-labs`
,
`byteplus`
,
`celeris`
,
`cerebras`
,
`chutes`
,
`cirrascale`
,
`clarifai`
,
`claude-on-aws`
,
`cloudflare`
,
`cohere`
,
`coreweave`
,
`cosine`
,
`crusoe`
,
`darkbloom`
,
`databricks`
,
`decart`
,
`deepgram`
,
`deepinfra`
,
`deepseek`
,
`dekallm`
,
`digitalocean`
,
`doubleword`
,
`elevenlabs`
,
`fal`
,
`featherless`
,
`fireworks`
,
`fish-audio`
,
`friendli`
,
`gmicloud`
,
`google-ai-studio`
,
`google-vertex`
,
`groq`
,
`heygen`
,
`hyperbolic`
,
`inception`
,
`inceptron`
,
`inferact-vllm`
,
`inference-net`
,
`infermatic`
,
`inflection`
,
`io-net`
,
`ionstream`
,
`krea`
,
`kt`
,
`langchain`
,
`liquid`
,
`makora`
,
`mancer`
,
`mara`
,
`meta`
,
`minimax`
,
`mistral`
,
`modal`
,
`modelrun`
,
`modular`
,
`moonshotai`
,
`morph`
,
`near-ai`
,
`nebius`
,
`nex-agi`
,
`nextbit`
,
`novita`
,
`nscale`
,
`nvidia`
,
`ollama`
,
`open-inference`
,
`openai`
,
`parallel`
,
`parasail`
,
`pareto-alpha`
,
`pareto-inference`
,
`particle-ai`
,
`pearl-research`
,
`perceptron`
,
`perplexity`
,
`phala`
,
`poolside`
,
`primalabs`
,
`primeintellect`
,
`quiver`
,
`recraft`
,
`recursive`
,
`reka`
,
`relace`
,
`respan`
,
`river`
,
`runway`
,
`sail-research`
,
`sakana`
,
`sakana-ai`
,
`sambanova`
,
`scaledown`
,
`seed`
,
`siliconflow`
,
`sourceful`
,
`speechify`
,
`stepfun`
,
`streamlake`
,
`switchpoint`
,
`tencent`
,
`tenstorrent`
,
`thinkingmachines`
,
`together`
,
`typesafe`
,
`unbiased`
,
`upstage`
,
`venice`
,
`voyageai`
,
`wafer`
,
`wandb`
,
`wandb-legacy`
,
`xai`
,
`xiaomi`
,
`z-ai`
Example:
`"openai"`
#### Response

List of BYOK credentials
[](#response-data)
data
object\[\]
required
List of BYOK credentials.
> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of BYOK credentials matching the filters.
Example:
`1`
