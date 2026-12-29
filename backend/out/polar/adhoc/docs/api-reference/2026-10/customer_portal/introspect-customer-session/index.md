---
title: Introspect Customer Session - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/customer_portal/introspect-customer-session
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:21.859234Z'
content_hash: 8d46f590a54d1e26ac48cc4612d972235c64ee92ca5a979430660ab23d68307e
breadcrumbs: []
parent: null
order: 493
license: null
---

Sessions

# Introspect Customer Session <a id="page-title"></a>

Introspect the current session and return its information.
**Scopes**: `customer_portal:read` `customer_portal:write`
GET
/
v1
/
customer-portal
/
customer-session
/
introspect
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.customer_session.introspect()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.customerSession.introspect();
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-portal/customer-session/introspect \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/customer-session/introspect', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/customer-session/introspect",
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

	url := "https://api.polar.sh/v1/customer-portal/customer-session/introspect"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/customer-session/introspect")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/customer-session/introspect")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200

```json
{
  "expires_at": "2026-01-01T00:00:00.000000Z",
  "return_url": "<string>"
}
```

#### Authorizations
customer\_session
member\_session
Authorization
string
header
required

Customer session tokens are specific tokens that are used to authenticate customers on your organization. You can create those sessions programmatically using the [Create Customer Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:read
customer\_session
customer_portal:write
customer\_session
customer_portal:read
member\_session
customer_portal:write
member\_session

#### Response
200 - application/json

Successful Response
expires_at
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
return_url
string | null
required
