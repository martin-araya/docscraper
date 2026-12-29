Promote a container file into workspace documents

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote"

headers = {"Authorization": "Bearer <token>"}

response = requests.post(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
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

	url := "https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote"

	req, _ := http.NewRequest("POST", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/containers/{container_id}/files/{file_id}/promote")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "_shape": "openrouter",
  "created_at": "2026-08-23T00:00:00Z",
  "downloadable": true,
  "filename": "out/report.csv",
  "id": "or_file_011CNha8iCJcU1wXNR6q4V8w",
  "mime_type": "text/csv",
  "size_bytes": 123,
  "type": "file"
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
    "code": 413,
    "message": "Request payload too large"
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
    "code": 499,
    "message": "The request was cancelled."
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
