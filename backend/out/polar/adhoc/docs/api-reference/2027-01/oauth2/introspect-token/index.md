---
title: Introspect Token - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/oauth2/introspect-token
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:28.491169Z'
content_hash: 4b4d8aac9f1df3a5a7bb49c6755fe7f3f1bdff7d793fd77731c4e5e2007266e5
breadcrumbs: []
parent: null
order: 814
license: null
---

OAuth 2.0

# Introspect Token <a id="page-title"></a>

Get information about an access token.
POST
/
v1
/
oauth2
/
introspect
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.oauth2.introspect_token()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.oauth2.introspectToken();
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/oauth2/introspect \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'token=<string>' \
  --data 'client_id=<string>' \
  --data 'client_secret=<string>'
```

```javascript
const options = {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: new URLSearchParams({token: '<string>', client_id: '<string>', client_secret: '<string>'})
};

fetch('https://api.polar.sh/v1/oauth2/introspect', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/oauth2/introspect",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => "token=%3Cstring%3E&client_id=%3Cstring%3E&client_secret=%3Cstring%3E",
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

	url := "https://api.polar.sh/v1/oauth2/introspect"

	payload := strings.NewReader("token=%3Cstring%3E&client_id=%3Cstring%3E&client_secret=%3Cstring%3E")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Content-Type", "application/x-www-form-urlencoded")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/oauth2/introspect")
  .header("Content-Type", "application/x-www-form-urlencoded")
  .body("token=%3Cstring%3E&client_id=%3Cstring%3E&client_secret=%3Cstring%3E")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/oauth2/introspect")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Content-Type"] = 'application/x-www-form-urlencoded'
request.body = "token=%3Cstring%3E&client_id=%3Cstring%3E&client_secret=%3Cstring%3E"

response = http.request(request)
puts response.read_body
```
200

```json
{
  "active": true,
  "client_id": "<string>",
  "token_type": "access_token",
  "scope": "<string>",
  "sub_type": "user",
  "sub": "<string>",
  "organizations": [
    "<string>"
  ],
  "aud": "<string>",
  "iss": "<string>",
  "exp": 123,
  "iat": 123
}
```

#### Body
application/x-www-form-urlencoded
token
string
required
client_id
string
required
client_secret
string
required
token_type_hint
enum\<string\> | null
Available options
:
`access_token`
,
`refresh_token`

#### Response
200 - application/json

Successful Response
active
boolean
required
client_id
string
required
token_type
enum\<string\>
required
Available options
:
`access_token`
,
`refresh_token`
scope
string
required
sub_type
enum\<string\>
required
Available options
:
`user`
,
`organization`
sub
string
required
organizations
string\[\]
required
aud
string
required
iss
string
required
exp
integer
required
iat
integer
required
