---
title: Get User Info - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/oauth2/get-user-info
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:33.176700Z'
content_hash: bd1c39a1e0c5aa661eb775eceb216ed9c0c71a58c218c88d49c5c2c783c76ffa
breadcrumbs: []
parent: null
order: 365
license: null
---

OAuth 2.0

# Get User Info <a id="page-title"></a>

Get information about the authenticated user.
GET
/
v1
/
oauth2
/
userinfo
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.oauth2.userinfo()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.oauth2.userinfo();
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/oauth2/userinfo
```

```javascript
const options = {method: 'GET'};

fetch('https://api.polar.sh/v1/oauth2/userinfo', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/oauth2/userinfo",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "GET",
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

	url := "https://api.polar.sh/v1/oauth2/userinfo"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/oauth2/userinfo")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/oauth2/userinfo")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```
200

```json
{
  "sub": "<string>",
  "name": "<string>",
  "email": "<string>",
  "email_verified": true
}
```

#### Response
200 - application/json

Successful Response
sub
string
required
name
string | null
email
string | null
email_verified
boolean | null
