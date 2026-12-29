Poll an image generation job

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/images/jobs/{jobId} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/images/jobs/{jobId}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/images/jobs/{jobId}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/images/jobs/{jobId}",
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

	url := "https://openrouter.ai/api/v1/images/jobs/{jobId}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/images/jobs/{jobId}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/images/jobs/{jobId}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "expires_at": 1748458800,
  "generation_id": "gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "id": "gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "polling_url": "https://openrouter.ai/api/v1/images/jobs/gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "status": "completed",
  "urls": [
    "https://openrouter.ai/api/v1/images/media/..."
  ],
  "usage": {
    "completion_tokens": 4175,
    "cost": 0.04,
    "prompt_tokens": 0,
    "total_tokens": 4175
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
    "code": 500,
    "message": "Internal Server Error"
  }
}
```
GET
/
images
/
jobs
/
{jobId}
Poll an image generation job

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/images/jobs/{jobId} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/images/jobs/{jobId}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/images/jobs/{jobId}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/images/jobs/{jobId}",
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

	url := "https://openrouter.ai/api/v1/images/jobs/{jobId}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/images/jobs/{jobId}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/images/jobs/{jobId}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "expires_at": 1748458800,
  "generation_id": "gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "id": "gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "polling_url": "https://openrouter.ai/api/v1/images/jobs/gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt",
  "status": "completed",
  "urls": [
    "https://openrouter.ai/api/v1/images/media/..."
  ],
  "usage": {
    "completion_tokens": 4175,
    "cost": 0.04,
    "prompt_tokens": 0,
    "total_tokens": 4175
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
[](#parameter-job-id)
jobId
string
required
Minimum string length
: 
`1`
Example:

`"gen-img-1789480874-Ab3dEf9hIjKlMnOpQrSt"`
#### Response

Image generation job status
An asynchronous image generation job
[](#response-id)
id
string
required
The image job ID, in the `` gen-img-<timestamp>-<20 alphanumerics> `` generation ID format.
[](#response-polling-url)
polling_url
string
required
Absolute URL on the job’s OpenRouter regional host. Use it as returned to poll the job with your API key.
[](#response-status)
status
enum\<string\>
required
Available options
:
`pending`
,
`in_progress`
,
`completed`
,
`failed`
[](#response-error)
error
string
Why the job failed. Present once `status` is `failed`.
[](#response-expires-at)
expires_at
integer
Unix timestamp in seconds of the earliest expiry among `urls`. Present once `status` is `completed`.
[](#response-generation-id)
generation_id
string
The generation ID associated with this image generation job.
[](#response-urls)
urls
string\[\]
Signed download URLs for OpenRouter's stored copy of each output, in output order, usable without an API key until `expires_at`. Anyone holding a URL can download that output until it expires, so treat it like a secret. Present once `status` is `completed`.
[](#response-usage)
usage
object
Token and cost usage for the image generation request, when available
> **Show child attributes**
Example:

```json
{  "completion_tokens": 4175,  "cost": 0.04,  "prompt_tokens": 0,  "total_tokens": 4175}
```
