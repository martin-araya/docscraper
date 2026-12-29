List all models and their properties

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/models",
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

	url := "https://openrouter.ai/api/v1/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/models")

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
      "architecture": {
        "input_modalities": [
          "text"
        ],
        "instruct_type": "chatml",
        "modality": "text->text",
        "output_modalities": [
          "text"
        ],
        "tokenizer": "GPT"
      },
      "canonical_slug": "openai/gpt-4",
      "context_length": 8192,
      "created": 1692901234,
      "default_parameters": null,
      "description": "GPT-4 is a large multimodal model that can solve difficult problems with greater accuracy.",
      "endpoints": [
        "/api/v1/chat/completions",
        "/api/v1/completions",
        "/api/v1/messages",
        "/api/v1/responses"
      ],
      "expiration_date": null,
      "id": "openai/gpt-4",
      "is_open_weight": false,
      "knowledge_cutoff": null,
      "links": {
        "details": "/api/v1/models/openai/gpt-4/endpoints"
      },
      "name": "GPT-4",
      "per_request_limits": null,
      "pricing": {
        "completion": "0.00006",
        "image": "0",
        "prompt": "0.00003",
        "request": "0"
      },
      "supported_parameters": [
        "temperature",
        "top_p",
        "max_tokens"
      ],
      "supported_voices": null,
      "top_provider": {
        "context_length": 8192,
        "is_moderated": true,
        "max_completion_tokens": 4096
      }
    }
  ]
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
    "code": 408,
    "message": "Operation timed out. Please try again later."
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
    "code": 429,
    "message": "Rate limit exceeded"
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

```json
{
  "error": {
    "code": 503,
    "message": "Service temporarily unavailable"
  }
}
```
GET
/
models
List all models and their properties

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/models \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/models"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/models', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/models",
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

	url := "https://openrouter.ai/api/v1/models"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/models")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/models")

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
      "architecture": {
        "input_modalities": [
          "text"
        ],
        "instruct_type": "chatml",
        "modality": "text->text",
        "output_modalities": [
          "text"
        ],
        "tokenizer": "GPT"
      },
      "canonical_slug": "openai/gpt-4",
      "context_length": 8192,
      "created": 1692901234,
      "default_parameters": null,
      "description": "GPT-4 is a large multimodal model that can solve difficult problems with greater accuracy.",
      "endpoints": [
        "/api/v1/chat/completions",
        "/api/v1/completions",
        "/api/v1/messages",
        "/api/v1/responses"
      ],
      "expiration_date": null,
      "id": "openai/gpt-4",
      "is_open_weight": false,
      "knowledge_cutoff": null,
      "links": {
        "details": "/api/v1/models/openai/gpt-4/endpoints"
      },
      "name": "GPT-4",
      "per_request_limits": null,
      "pricing": {
        "completion": "0.00006",
        "image": "0",
        "prompt": "0.00003",
        "request": "0"
      },
      "supported_parameters": [
        "temperature",
        "top_p",
        "max_tokens"
      ],
      "supported_voices": null,
      "top_provider": {
        "context_length": 8192,
        "is_moderated": true,
        "max_completion_tokens": 4096
      }
    }
  ]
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
    "code": 408,
    "message": "Operation timed out. Please try again later."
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
    "code": 429,
    "message": "Rate limit exceeded"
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

```json
{
  "error": {
    "code": 503,
    "message": "Service temporarily unavailable"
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

Number of records to skip for pagination. When both offset and limit are omitted, the full list is returned
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-limit)
limit
integer
default:
500
Maximum number of records to return (max 1000). When both offset and limit are omitted, the full list is returned
Required range
: 
`` 1 <= x <= 1000 ``
Example:
`500`
[](#parameter-category)
category
enum\<string\>
Filter models by use case category
Available options
:
`programming`
,
`roleplay`
,
`marketing`
,
`marketing/seo`
,
`technology`
,
`science`
,
`translation`
,
`legal`
,
`finance`
,
`health`
,
`trivia`
,
`academia`
Example:
`"programming"`
[](#parameter-supported-parameters)
supported_parameters
string
Filter models by supported parameter (comma-separated)
Example:
`"temperature"`
[](#parameter-output-modalities)
output_modalities
string
Filter models by output modality. Accepts a comma-separated list of modalities (text, image, embeddings, audio, video, rerank, decisions, speech, transcription) or "all" to include all models. Defaults to "text".
Example:
`"text"`
[](#parameter-sort)
sort
enum\<string\>
Sort the returned models server-side. Prefer this over fetching the full list and sorting client-side. Options: pricing-low-to-high, pricing-high-to-low (average prompt/completion price), context-high-to-low (context length), throughput-high-to-low, latency-low-to-high (recent median performance), most-popular, top-weekly (tokens processed in the last week), newest (creation date), -high-to-low for each Artificial Analysis index (the coding and agentic sorts are deprecated: Artificial Analysis has retired those indexes, so they order by canonical slug and variant alone), design-arena-elo-high-to-low (best Design Arena ELO across arenas). Models without a score for the chosen benchmark are placed last. The decision sort ranks decision models, so pass output\_modalities=decisions or all with it. When omitted, the existing default ordering is preserved.
Available options
:
`most-popular`
,
`newest`
,
`top-weekly`
,
`pricing-low-to-high`
,
`pricing-high-to-low`
,
`context-high-to-low`
,
`throughput-high-to-low`
,
`latency-low-to-high`
,
`intelligence-high-to-low`
,
`coding-high-to-low`
,
`agentic-high-to-low`
,
`finance-and-accounting-high-to-low`
,
`strategy-and-ops-high-to-low`
,
`legal-high-to-low`
,
`healthcare-and-medical-high-to-low`
,
`engineering-high-to-low`
,
`economics-high-to-low`
,
`cyber-high-to-low`
,
`openness-high-to-low`
,
`multilingual-high-to-low`
,
`decision-high-to-low`
,
`design-arena-elo-high-to-low`
Example:
`"newest"`
[](#parameter-use-rss)
use_rss
string
Return results as RSS feed
Example:
`"true"`
[](#parameter-use-rss-chat-links)
use_rss_chat_links
string
Use chat links in RSS feed items
Example:
`"true"`
[](#parameter-q)
q
string
Free-text search by model name or slug.
Example:
`"gpt-4"`
[](#parameter-input-modalities)
input_modalities
string
Filter models by input modality. Comma-separated list of: text, image, audio, file.
Example:
`"text,image"`
[](#parameter-endpoints)
endpoints
string
Filter models by the request API paths they serve, as listed in each model's `endpoints` field. Comma-separated; a model must serve every listed path. Valid values: /api/v1/chat/completions, /api/v1/completions, /api/v1/messages, /api/v1/responses, /api/v1/embeddings, /api/v1/rerank, /api/alpha/decisions, /api/alpha/extractions, /api/v1/videos, /api/v1/audio/speech, /api/v1/audio/transcriptions, /api/v1/images, /api/v1/batches. When set without `output_modalities`, models of every output modality are considered (the companion `/api/alpha/extractions` route is served by text and decisions models alike).
Example:
`"/api/alpha/extractions"`
[](#parameter-context)
context
integer
Minimum context length (tokens). Models with smaller context are excluded.
Required range
: 
`` x >= 1 ``
Example:
`128000`
[](#parameter-one-of-0)
min_price
number | null
Minimum prompt price in $/M tokens.
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-one-of-0)
max_price
number | null
Maximum prompt price in $/M tokens.
Required range
: 
`` x >= 0 ``
Example:
`10`
[](#parameter-arch)
arch
string
Filter models by architecture/model family (e.g. GPT, Claude, Gemini, Llama).
Example:
`"GPT"`
[](#parameter-model-authors)
model_authors
string
Filter models by the organization that created the model. Comma-separated list of author slugs.
Example:
`"openai,anthropic"`
[](#parameter-providers)
providers
string
Filter models by hosting provider. Comma-separated list of provider names.
Example:
`"OpenAI,Anthropic"`
[](#parameter-distillable)
distillable
enum\<string\>
Filter by distillation capability. "true" returns only distillable models, "false" excludes them.
Available options
:
`true`
,
`false`
Example:
`"true"`
[](#parameter-zdr)
zdr
enum\<string\>
When set to "true", return only models with zero data retention endpoints.
Available options
:
`true`
Example:
`"true"`
[](#parameter-region)
region
enum\<string\>
Filter to models with endpoints in the given data region ("eu" or "us").
Available options
:
`eu`
,
`us`
Example:
`"eu"`
[](#parameter-one-of-0)
min_output_price
number | null
Minimum completion (output) price in $/M tokens.
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-one-of-0)
max_output_price
number | null
Maximum completion (output) price in $/M tokens.
Required range
: 
`` x >= 0 ``
Example:
`10`
[](#parameter-one-of-0)
min_age_days
integer | null
Minimum model age in days since its creation date.
Required range
: 
`` x >= 0 ``
Example:
`0`
[](#parameter-one-of-0)
max_age_days
integer | null
Maximum model age in days since its creation date.
Required range
: 
`` x >= 0 ``
Example:
`90`
[](#parameter-one-of-0)
min_intelligence_index
number | null
Minimum Artificial Analysis Intelligence Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_intelligence_index
number | null
Maximum Artificial Analysis Intelligence Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_coding_index
number | null
Deprecated: Artificial Analysis has retired its Coding Index; no model has a score, so this matches no model.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_coding_index
number | null
Deprecated: Artificial Analysis has retired its Coding Index; no model has a score, so this matches no model.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_agentic_index
number | null
Deprecated: Artificial Analysis has retired its Agentic Index; no model has a score, so this matches no model.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_agentic_index
number | null
Deprecated: Artificial Analysis has retired its Agentic Index; no model has a score, so this matches no model.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_finance_and_accounting_index
number | null
Minimum Artificial Analysis Finance & Accounting Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_finance_and_accounting_index
number | null
Maximum Artificial Analysis Finance & Accounting Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_strategy_and_ops_index
number | null
Minimum Artificial Analysis Strategy & Ops Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_strategy_and_ops_index
number | null
Maximum Artificial Analysis Strategy & Ops Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_legal_index
number | null
Minimum Artificial Analysis Legal Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_legal_index
number | null
Maximum Artificial Analysis Legal Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_healthcare_and_medical_index
number | null
Minimum Artificial Analysis Healthcare & Medical Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_healthcare_and_medical_index
number | null
Maximum Artificial Analysis Healthcare & Medical Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_engineering_index
number | null
Minimum Artificial Analysis Engineering Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_engineering_index
number | null
Maximum Artificial Analysis Engineering Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_economics_index
number | null
Minimum Artificial Analysis Economics Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_economics_index
number | null
Maximum Artificial Analysis Economics Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_cyber_index
number | null
Minimum Artificial Analysis Cyber Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_cyber_index
number | null
Maximum Artificial Analysis Cyber Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_openness_index
number | null
Minimum Artificial Analysis Openness Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_openness_index
number | null
Maximum Artificial Analysis Openness Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_multilingual_index
number | null
Minimum Artificial Analysis Multilingual Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_multilingual_index
number | null
Maximum Artificial Analysis Multilingual Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_decision_index
number | null
Minimum Artificial Analysis Decision Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`50`
[](#parameter-one-of-0)
max_decision_index
number | null
Maximum Artificial Analysis Decision Index score (0-100); unscored models are excluded.
Required range
: 
`` x >= 0 ``
Example:
`100`
[](#parameter-one-of-0)
min_tool_success_rate
number | null
Minimum tool-calling success rate, as a fraction in \[0, 1\] (e.g. 0.9 = 90% of requests finishing with a tool\_calls finish reason).
Required range
: 
`` 0 <= x <= 1 ``
Example:
`0.9`
[](#parameter-one-of-0)
max_tool_success_rate
number | null
Maximum tool-calling success rate, as a fraction in \[0, 1\].
Required range
: 
`` 0 <= x <= 1 ``
Example:
`1`
#### Response

Returns a list of models or RSS feed
List of available models
[](#response-data)
data
object\[\]
required
List of available models
> **Show child attributes**
Example:

```json
[  {    "architecture": {      "input_modalities": ["text"],      "instruct_type": "chatml",      "modality": "text->text",      "output_modalities": ["text"],      "tokenizer": "GPT"    },    "canonical_slug": "openai/gpt-4",    "context_length": 8192,    "created": 1692901234,    "default_parameters": null,    "description": "GPT-4 is a large multimodal model that can solve difficult problems with greater accuracy.",    "endpoints": [      "/api/v1/chat/completions",      "/api/v1/completions",      "/api/v1/messages",      "/api/v1/responses"    ],    "expiration_date": null,    "id": "openai/gpt-4",    "is_open_weight": false,    "knowledge_cutoff": null,    "links": {      "details": "/api/v1/models/openai/gpt-4/endpoints"    },    "name": "GPT-4",    "per_request_limits": null,    "pricing": {      "completion": "0.00006",      "image": "0",      "prompt": "0.00003",      "request": "0"    },    "supported_parameters": ["temperature", "top_p", "max_tokens"],    "supported_voices": null,    "top_provider": {      "context_length": 8192,      "is_moderated": true,      "max_completion_tokens": 4096    }  }]
```
[](#response-links)
links
object
required

Pagination links
> **Show child attributes**
[](#response-total-count)
total_count
integer
required

Total number of models matching the query
Example:
`150`
