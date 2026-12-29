---
title: List Organization Embed Hosts - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organizations/list-organization-embed-hosts
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:13.002647Z'
content_hash: 25f38c769f7f8d6b061b3d66621487368b1fb2cdacc0ae535fa367d9c384f83f
breadcrumbs: []
parent: null
order: 708
license: null
---

Organizations

# List Organization Embed Hosts <a id="page-title"></a>

List the hosts allowed to embed an organization’s checkout.
**Scopes**: `organizations:read` `organizations:write`
GET
/
v1
/
organizations
/
{id}
/
embed-hosts
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.organizations.list_embed_hosts(
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizations.listEmbedHosts(
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/organizations/{id}/embed-hosts \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/organizations/{id}/embed-hosts', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/{id}/embed-hosts",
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

	url := "https://api.polar.sh/v1/organizations/{id}/embed-hosts"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/organizations/{id}/embed-hosts")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}/embed-hosts")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "hosts": [
    "<string>"
  ]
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
organizations:read
pat
organizations:write
pat
organizations:read
oat
organizations:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Response
200
application/json

Successful Response
hosts
string\[\]
required
Hosts allowed to embed this organization's checkout. An entry is a host and an optional port, without a scheme: HTTPS is always allowed, and HTTP too for local hosts — `localhost`, any `.localhost` or `.local` name, and loopback or private addresses. `*.example.com` matches any subdomain, but not `example.com` itself. An app origin such as `chrome-extension://abcdef` carries its scheme, having no host to match on.
