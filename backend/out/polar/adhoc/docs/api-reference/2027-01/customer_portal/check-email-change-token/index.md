---
title: Check Email Change Token - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/check-email-change-token
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:12.493970Z'
content_hash: bfad147f882fb9092926e3cbae8acd16c4c1c41559979f1f416e1ef8a8205995
breadcrumbs: []
parent: null
order: 720
license: null
---

Customer Portal API

# Check Email Change Token <a id="page-title"></a>

Check if an email change verification token is still valid.
GET
/
v1
/
customer-portal
/
customers
/
me
/
email-update
/
check
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

polar.customer_portal.customers.check_email_update(
    token='string',
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.customerPortal.customers.checkEmailUpdate(
  {
    "token": "string"
  },
);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-portal/customers/me/email-update/check
```

```javascript
const options = {method: 'GET'};

fetch('https://api.polar.sh/v1/customer-portal/customers/me/email-update/check', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/customers/me/email-update/check",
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

	url := "https://api.polar.sh/v1/customer-portal/customers/me/email-update/check"

	req, _ := http.NewRequest("GET", url, nil)

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/customers/me/email-update/check")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/customers/me/email-update/check")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)

response = http.request(request)
puts response.read_body
```
422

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

#### Query Parameters
token
string
required

#### Response
204

Token is valid.
