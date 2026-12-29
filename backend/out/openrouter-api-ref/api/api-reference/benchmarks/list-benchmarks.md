List Benchmarks

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/benchmarks \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/benchmarks"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/benchmarks', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/benchmarks",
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

	url := "https://openrouter.ai/api/v1/benchmarks"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/benchmarks")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/benchmarks")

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
      "agentic_index": null,
      "coding_index": null,
      "cyber_index": 36.4,
      "decision_index": 75.7,
      "display_name": "GPT-4o",
      "economics_index": 57.2,
      "engineering_index": 60.4,
      "finance_and_accounting_index": 58.1,
      "healthcare_and_medical_index": 56.9,
      "intelligence_index": 71.4,
      "legal_index": 52.3,
      "model_permaslug": "openai/gpt-4o",
      "multilingual_index": 82,
      "openness_index": 33.3,
      "pricing": {
        "completion": "0.00001",
        "prompt": "0.0000025"
      },
      "source": "artificial-analysis",
      "strategy_and_ops_index": 61.7
    },
    {
      "accuracy": 0.72,
      "accuracy_stddev": 0.03,
      "avg_cost_per_task": 0.002,
      "benchmark_type": "gpqa_diamond",
      "display_name": "GPT-4o",
      "last_run_timestamp": "2026-06-03T12:00:00Z",
      "model_permaslug": "openai/gpt-4o",
      "source": "openrouter",
      "total_tasks": 300
    }
  ],
  "meta": {
    "as_of": "2026-06-03T12:00:00Z",
    "citation": null,
    "model_count": 1,
    "source": null,
    "source_url": null,
    "task_type": null,
    "version": "v1"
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
GET
/
benchmarks
List Benchmarks

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/benchmarks \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/benchmarks"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/benchmarks', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/benchmarks",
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

	url := "https://openrouter.ai/api/v1/benchmarks"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/benchmarks")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/benchmarks")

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
      "agentic_index": null,
      "coding_index": null,
      "cyber_index": 36.4,
      "decision_index": 75.7,
      "display_name": "GPT-4o",
      "economics_index": 57.2,
      "engineering_index": 60.4,
      "finance_and_accounting_index": 58.1,
      "healthcare_and_medical_index": 56.9,
      "intelligence_index": 71.4,
      "legal_index": 52.3,
      "model_permaslug": "openai/gpt-4o",
      "multilingual_index": 82,
      "openness_index": 33.3,
      "pricing": {
        "completion": "0.00001",
        "prompt": "0.0000025"
      },
      "source": "artificial-analysis",
      "strategy_and_ops_index": 61.7
    },
    {
      "accuracy": 0.72,
      "accuracy_stddev": 0.03,
      "avg_cost_per_task": 0.002,
      "benchmark_type": "gpqa_diamond",
      "display_name": "GPT-4o",
      "last_run_timestamp": "2026-06-03T12:00:00Z",
      "model_permaslug": "openai/gpt-4o",
      "source": "openrouter",
      "total_tasks": 300
    }
  ],
  "meta": {
    "as_of": "2026-06-03T12:00:00Z",
    "citation": null,
    "model_count": 1,
    "source": null,
    "source_url": null,
    "task_type": null,
    "version": "v1"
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

#### Authorizations
[](#authorization-authorization)
Authorization
string
header
required

API key as bearer token in Authorization header
#### Query Parameters
[](#parameter-source)
source
enum\<string\>

Benchmark source to query. Determines the shape of the returned items. When omitted, returns results from all sources.
Available options
:
`artificial-analysis`
,
`design-arena`
,
`openrouter`
Example:
`"artificial-analysis"`
[](#parameter-task-type)
task_type
enum\<string\>
Filter results by task type. Every value except `search` names the Artificial Analysis index of the same name and returns only models scored on it, best first (`coding` and `agentic` are deprecated: Artificial Analysis has retired those indexes and returns no item for them). Design Arena answers only `coding`, `intelligence` and `agentic`, and OpenRouter's own evals only `intelligence` and `agentic`. `search` returns OpenRouter search benchmark results only.
Available options
:
`intelligence`
,
`coding`
,
`agentic`
,
`finance-and-accounting`
,
`strategy-and-ops`
,
`legal`
,
`healthcare-and-medical`
,
`engineering`
,
`economics`
,
`cyber`
,
`multilingual`
,
`decision`
,
`search`
Example:
`"intelligence"`
[](#parameter-benchmark-type)
benchmark_type
enum\<string\>
Return results for one exact OpenRouter benchmark. A `search_*` value narrows the response to search results only; a classic value narrows the OpenRouter items and leaves other sources' items as they are.
Available options
:
`gpqa_diamond`
,
`tau_bench_verified_airline`
,
`search_browsecomp`
,
`search_hle`
,
`search_dsqa`
,
`search_widesearch`
Example:
`"search_widesearch"`
[](#parameter-include-run-config)
include_run_config
boolean
default:
false
Search benchmarks only: include the published lane configuration whitelist in each search item. Defaults to false. The whitelist is limited to agent turn count, reasoning effort, and temperature so future harness configuration changes do not change the public contract.
Example:
`true`
[](#parameter-search-engine)
search_engine
string
OpenRouter search benchmarks only: filter by the search engine used.
Example:
`"exa"`
[](#parameter-search-surface)
search_surface
enum\<string\>
OpenRouter search benchmarks only: filter by the request surface the lane ran on.
Available options
:
`server-tool`
,
`plugin`
Example:
`"server-tool"`
[](#parameter-arena)
arena
enum\<string\>
Design Arena only: arena to query. Defaults to `models` when source is `design-arena`.
Available options
:
`models`
,
`builders`
,
`agents`
Example:
`"models"`
[](#parameter-category)
category
string
Design Arena only: category within the arena (e.g. `codecategories`, `uicomponent`, `gamedev`, `3d`, `dataviz`, `image`, `video`, `svg`). When omitted, returns all categories.
Example:
`"codecategories"`
[](#parameter-max-results)
max_results
integer
Maximum number of items to return. When omitted, all matching results are returned.
Required range
: 
`` x >= 1 ``
Example:
`50`
#### Response

Benchmark results filtered by the specified source and optional task type.
[](#response-data)
data
object\[\]
required
One model's Artificial Analysis index scores. Each score is the model's best on that index across the configurations Artificial Analysis evaluated (for example reasoning levels), so two indexes of one model can come from different configurations. The deprecated Coding Index and Agentic Index fields are null for every model: Artificial Analysis has retired those indexes.
> **Show child attributes**
Example:

```json
{  "agentic_index": null,  "coding_index": null,  "cyber_index": 36.4,  "decision_index": 75.7,  "display_name": "GPT-4o",  "economics_index": 57.2,  "engineering_index": 60.4,  "finance_and_accounting_index": 58.1,  "healthcare_and_medical_index": 56.9,  "intelligence_index": 71.4,  "legal_index": 52.3,  "model_permaslug": "openai/gpt-4o",  "multilingual_index": 82,  "openness_index": 33.3,  "pricing": {    "completion": "0.00001",    "prompt": "0.0000025"  },  "source": "artificial-analysis",  "strategy_and_ops_index": 61.7}
```
[](#response-meta)
meta
object
required

> **Show child attributes**
Example:

```json
{  "as_of": "2026-06-03T12:00:00Z",  "citation": "Source: Artificial Analysis (artificialanalysis.ai) via OpenRouter (openrouter.ai/rankings).",  "model_count": 50,  "source": "artificial-analysis",  "source_url": "https://artificialanalysis.ai",  "task_type": null,  "version": "v1"}
```
