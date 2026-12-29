List batches

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/batches \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/batches"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/batches', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/batches",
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

	url := "https://openrouter.ai/api/v1/batches"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/batches")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/batches")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [],
  "first_id": null,
  "has_more": false,
  "last_id": null,
  "object": "list"
}
```

```json
{
  "error": {
    "code": 400,
    "message": "Invalid batch list query."
  }
}
```

```json
{
  "error": {
    "code": 401,
    "message": "No auth credentials found."
  }
}
```

```json
{
  "error": {
    "code": 429,
    "message": "Rate limit exceeded."
  }
}
```

```json
{
  "error": {
    "code": 500,
    "message": "Internal server error."
  }
}
```

```json
{
  "error": {
    "code": 502,
    "message": "Upstream batch-api is unavailable."
  }
}
```
GET
/
batches
List batches

```bash
curl --request GET \
  --url https://openrouter.ai/api/v1/batches \
  --header 'Authorization: Bearer <token>'
```

```python
import requests

url = "https://openrouter.ai/api/v1/batches"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://openrouter.ai/api/v1/batches', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://openrouter.ai/api/v1/batches",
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

	url := "https://openrouter.ai/api/v1/batches"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://openrouter.ai/api/v1/batches")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://openrouter.ai/api/v1/batches")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```

```json
{
  "data": [],
  "first_id": null,
  "has_more": false,
  "last_id": null,
  "object": "list"
}
```

```json
{
  "error": {
    "code": 400,
    "message": "Invalid batch list query."
  }
}
```

```json
{
  "error": {
    "code": 401,
    "message": "No auth credentials found."
  }
}
```

```json
{
  "error": {
    "code": 429,
    "message": "Rate limit exceeded."
  }
}
```

```json
{
  "error": {
    "code": 500,
    "message": "Internal server error."
  }
}
```

```json
{
  "error": {
    "code": 502,
    "message": "Upstream batch-api is unavailable."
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
[](#parameter-limit)
limit
integer

Maximum number of batches to return, from 1 through 100.
Example:
`20`
[](#parameter-after)
after
string
Batch id from the previous page's `last_id`.
Minimum string length
: 
`1`
Example:
`"batch_7a4b02"`
[](#parameter-status)
status
enum\<string\>\[\]
Repeat this parameter to include more than one status.
A batch status that is durably represented by the list data source. `finalizing` and `cancelling` are not accepted because stored jobs collapse those phases into `in_progress`.
Available options
:
`validating`
,
`in_progress`
,
`completed`
,
`failed`
,
`expired`
,
`cancelled`
Example:
```json
["completed", "failed"]
```json
[](#parameter-one-of-0)
created_after
string
string\<date\>
string\<date-time\>

Only include batches created strictly after this timestamp.
Pattern: 
`^\d+$`
Example:
`"2026-08-20T00:00:00Z"`
[](#parameter-one-of-0)
created_before
string
string\<date\>
string\<date-time\>
Only include batches created strictly before this timestamp.
Pattern: 
`^\d+$`
Example:
`"2026-08-20T00:00:00Z"`
#### Response

A newest-first page of batches.
A newest-first page of metadata-only batch objects.
[](#response-data)
data
object\[\]
required
> **Show child attributes**
[](#response-first-id-one-of-0)
first_id
string | null
required
[](#response-has-more)
has_more
boolean
required
[](#response-last-id-one-of-0)
last_id
string | null
required
[](#response-object)
object
enum\<string\>
required
Available options
:
`list`
