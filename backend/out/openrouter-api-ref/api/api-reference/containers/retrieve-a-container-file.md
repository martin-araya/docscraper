Retrieve a container file

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}",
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

	url := "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "bytes": 123,
  "container_id": "sess_abc123",
  "created_at": 1755640000,
  "id": "cfile_b3V0L3JlcG9ydC5jc3Y",
  "object": "container.file",
  "path": "out/report.csv",
  "source": "assistant"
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
containers
/
{container_id}
/
files
/
{file_id}
Retrieve a container file

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id} \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}",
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

	url := "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "bytes": 123,
  "container_id": "sess_abc123",
  "created_at": 1755640000,
  "id": "cfile_b3V0L3JlcG9ydC5jc3Y",
  "object": "container.file",
  "path": "out/report.csv",
  "source": "assistant"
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
#### Path Parameters
[](#parameter-container-id)
container_id
string
required

The canonical container id, exactly as returned in a bash/shell tool result — a restarted session has its own `-r<nonce>`-suffixed id. A session-derived id is always `sess_` + the sanitized session key, which is not necessarily the raw session id that was sent.
Example:
`"sess_abc123"`
[](#parameter-file-id)
file_id
string
required
Container file id (`cfile_` + base64url of the file path).
Example:
`"cfile_b3V0L3JlcG9ydC5jc3Y"`
#### Response

The container file.
[](#response-bytes)
bytes
integer
required
File size in bytes.
Example:
`123`
[](#response-container-id)
container_id
string
required
The container the file belongs to — echoes the `container_id` path parameter (OpenAI field name).
Example:
`"sess_abc123"`
[](#response-created-at)
created_at
integer
required
Unix timestamp (seconds) when the file was last synced.
Example:
`1755640000`
[](#response-id)
id
string
required
Container file id: `cfile_` + base64url of the file path.
Example:
`"cfile_b3V0L3JlcG9ydC5jc3Y"`
[](#response-object)
object
enum\<string\>
required
Available options
:
`container.file`
Example:
`"container.file"`
[](#response-path)
path
string
required
Container-relative file path.
Example:
`"out/report.csv"`
[](#response-source)
source
enum\<string\>
required
Container files are always produced by the assistant sandbox.
Available options
:
`assistant`
Example:
`"assistant"`
