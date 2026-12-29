Upload a file

```bash
curl --request POST \
  --url https://openrouter.ai/api/v1/files \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: multipart/form-data' \
  --form file=@example-file
```

```python
import requests

url = "https://openrouter.ai/api/v1/files"

files = { "file": ("example-file", open("example-file", "rb")) }
headers = {"Authorization": "Bearer <token>"}

response = requests.post(url, files=files, headers=headers)

print(response.text)
```

```javascript
const form = new FormData();
form.append('file', 'document.pdf');

const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

options.body = form;

fetch('https://openrouter.ai/api/v1/files', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/files",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => "-----011000010111000001101001\r\nContent-Disposition: form-data; name=\"file\"; filename=\"example-file\"\r\nContent-Type: application/octet-stream\r\n\r\ndocument.pdf\r\n-----011000010111000001101001--",
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>",
    "Content-Type: multipart/form-data"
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

	url := "https://openrouter.ai/api/v1/files"

	payload := strings.NewReader("-----011000010111000001101001\r\nContent-Disposition: form-data; name=\"file\"; filename=\"example-file\"\r\nContent-Type: application/octet-stream\r\n\r\ndocument.pdf\r\n-----011000010111000001101001--")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://openrouter.ai/api/v1/files")
  .header("Authorization", "Bearer <token>")
  .body("-----011000010111000001101001\r\nContent-Disposition: form-data; name=\"file\"; filename=\"example-file\"\r\nContent-Type: application/octet-stream\r\n\r\ndocument.pdf\r\n-----011000010111000001101001--")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/files")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request.body = "-----011000010111000001101001\r\nContent-Disposition: form-data; name=\"file\"; filename=\"example-file\"\r\nContent-Type: application/octet-stream\r\n\r\ndocument.pdf\r\n-----011000010111000001101001--"

response = http.request(request)
puts response.read_body
```

```json
{
  "created_at": "2025-01-01T00:00:00Z",
  "downloadable": false,
  "filename": "document.pdf",
  "id": "or_file_011CNha8iCJcU1wXNR6q4V8w",
  "mime_type": "application/pdf",
  "size_bytes": 1024000,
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
    "code": 502,
    "message": "Provider returned error"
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
