---
title: Delete Benefit - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/benefits/delete-benefit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:37.577609Z'
content_hash: d30741d1dc485762c310f3a33ccc9fade9d3f62bce9b1c5744f1ae78b7fc351e
breadcrumbs: []
parent: null
order: 447
license: null
---

Benefits

# Delete Benefit <a id="page-title"></a>

Delete a benefit.
>
> \[!WARNING\]
Every grants associated with the benefit will be revoked.
Users will lose access to the benefit.

**Scopes**: `benefits:write`
DELETE
/
v1
/
benefits
/
{id}
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

polar.benefits.delete(
    '00000000-0000-4000-8000-000000000000',
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.benefits.delete(
  "00000000-0000-4000-8000-000000000000",
);
```

```bash
curl --request DELETE \
  --url https://api.polar.sh/v1/benefits/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'DELETE', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/benefits/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/benefits/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "DELETE",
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

	url := "https://api.polar.sh/v1/benefits/{id}"

	req, _ := http.NewRequest("DELETE", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.delete("https://api.polar.sh/v1/benefits/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/benefits/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Delete.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
403
404
422

```json
{
  "error": "NotPermitted",
  "detail": "<string>"
}
```

```json
{
  "error": "ResourceNotFound",
  "detail": "<string>"
}
```

```json
{
  "detail": [
    {
      "loc": [
        "<string>"
      ],
      "msg": "<string>",
      "type": "<string>",
      "input": "<unknown>",
      "ctx": {}
    }
  ]
}
```

#### Authorizations
pat
oat
Authorization
string
header
required

You can generate a Personal Access Token from your [settings](https://polar.sh/settings).
#### Scopes
benefits:write
pat
benefits:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The benefit ID.
#### Response
204

Benefit deleted.
