---
title: Request Token - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/oauth2/request-token
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:11.932184Z'
content_hash: 88f89aeff3259daf1cc2738def49e78a160d8c52795d38b1405d77bb237b18d7
breadcrumbs: []
parent: null
order: 580
license: null
---

OAuth 2.0

# Request Token <a id="page-title"></a>

Request an access token using a valid grant.
POST
/
v1
/
oauth2
/
token
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.oauth2.request_token()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.oauth2.requestToken();
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/oauth2/token \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data grant_type=authorization_code \
  --data 'client_id=<string>' \
  --data 'client_secret=<string>' \
  --data 'code=<string>' \
  --data 'redirect_uri=<string>'
```

```javascript
const options = {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: new URLSearchParams({
    grant_type: 'authorization_code',
    client_id: '<string>',
    client_secret: '<string>',
    code: '<string>',
    redirect_uri: '<string>'
  })
};

fetch('https://api.polar.sh/v1/oauth2/token', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/oauth2/token",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => "grant_type=authorization_code&client_id=%3Cstring%3E&client_secret=%3Cstring%3E&code=%3Cstring%3E&redirect_uri=%3Cstring%3E",
  CURLOPT_HTTPHEADER => [
    "Content-Type: application/x-www-form-urlencoded"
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

	url := "https://api.polar.sh/v1/oauth2/token"

	payload := strings.NewReader("grant_type=authorization_code&client_id=%3Cstring%3E&client_secret=%3Cstring%3E&code=%3Cstring%3E&redirect_uri=%3Cstring%3E")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Content-Type", "application/x-www-form-urlencoded")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/oauth2/token")
  .header("Content-Type", "application/x-www-form-urlencoded")
  .body("grant_type=authorization_code&client_id=%3Cstring%3E&client_secret=%3Cstring%3E&code=%3Cstring%3E&redirect_uri=%3Cstring%3E")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/oauth2/token")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Content-Type"] = 'application/x-www-form-urlencoded'
request.body = "grant_type=authorization_code&client_id=%3Cstring%3E&client_secret=%3Cstring%3E&code=%3Cstring%3E&redirect_uri=%3Cstring%3E"

response = http.request(request)
puts response.read_body
```
200

```json
{
  "access_token": "<string>",
  "token_type": "Bearer",
  "expires_in": 123,
  "scope": "<string>",
  "refresh_token": "<string>",
  "id_token": "<string>"
}
```

#### Body
application/x-www-form-urlencoded

grant_type
string
required
Allowed value: 
`"authorization_code"`
client_id
string
required
client_secret
string
required
code
string
required
redirect_uri
string\<uri\>
required
Required string length
: 
`1 - 2083`
#### Response
200 - application/json

Successful Response
access_token
string
required
token_type
string
required
Allowed value: 
`"Bearer"`
expires_in
integer
required
scope
string
required
refresh_token
string | null
id_token
string | null
