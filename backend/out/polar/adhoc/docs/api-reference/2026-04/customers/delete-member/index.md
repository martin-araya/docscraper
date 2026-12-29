---
title: Delete Member - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customers/delete-member
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:10.376041Z'
content_hash: 477b57e3fb0d1da652c6cf099c110fa071f033b7eef0dca879c30b4cf718c72f
breadcrumbs: []
parent: null
order: 239
license: null
---

Members

# Delete Member <a id="page-title"></a>

Delete a member of a customer.
**Scopes**: `members:write`
DELETE
/
v1
/
customers
/
{id}
/
members
/
{member_id}
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

polar.customers.members.delete(
    '00000000-0000-4000-8000-000000000000',
    '00000000-0000-4000-8000-000000000000',
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.customers.members.delete(
  "00000000-0000-4000-8000-000000000000",
  "00000000-0000-4000-8000-000000000000",
);
```

```bash
curl --request DELETE \
  --url https://api.polar.sh/v1/customers/{id}/members/{member_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'DELETE', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customers/{id}/members/{member_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customers/{id}/members/{member_id}",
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

	url := "https://api.polar.sh/v1/customers/{id}/members/{member_id}"

	req, _ := http.NewRequest("DELETE", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.delete("https://api.polar.sh/v1/customers/{id}/members/{member_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customers/{id}/members/{member_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Delete.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
404
422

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
members:write
pat
members:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The customer ID.
member_id
string\<uuid\>
required
#### Response
204

Member deleted.
