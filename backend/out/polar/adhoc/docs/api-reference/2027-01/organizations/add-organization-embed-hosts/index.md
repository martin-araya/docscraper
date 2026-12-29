---
title: Add Organization Embed Hosts - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organizations/add-organization-embed-hosts
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:02.782525Z'
content_hash: 73baff200d6113ac99079e8e4c7dcc0e869fdf5b90c64e9470183152b89a74f6
breadcrumbs: []
parent: null
order: 709
license: null
---

Organizations

# Add Organization Embed Hosts <a id="page-title"></a>

Allow hosts to embed an organization’s checkout.
Hosts already on the list are left as they are.
**Scopes**: `organizations:write`
POST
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

response = polar.organizations.add_embed_hosts(
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    hosts=['example.com', '*.example.com', 'localhost:3000'],
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizations.addEmbedHosts(
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  {
    "hosts": [
      "example.com",
      "*.example.com",
      "localhost:3000"
    ]
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/organizations/{id}/embed-hosts \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "hosts": [
    "example.com",
    "*.example.com",
    "localhost:3000"
  ]
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({hosts: ['example.com', '*.example.com', 'localhost:3000']})
};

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
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'hosts' => [
        'example.com',
        '*.example.com',
        'localhost:3000'
    ]
  ]),
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>",
    "Content-Type: application/json"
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

	url := "https://api.polar.sh/v1/organizations/{id}/embed-hosts"

	payload := strings.NewReader("{\n  \"hosts\": [\n    \"example.com\",\n    \"*.example.com\",\n    \"localhost:3000\"\n  ]\n}")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/organizations/{id}/embed-hosts")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"hosts\": [\n    \"example.com\",\n    \"*.example.com\",\n    \"localhost:3000\"\n  ]\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}/embed-hosts")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"hosts\": [\n    \"example.com\",\n    \"*.example.com\",\n    \"localhost:3000\"\n  ]\n}"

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
organizations:write
pat
organizations:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Body
application/json
hosts
string\[\]
required

Hosts allowed to embed this organization's checkout. An entry is a host and an optional port, without a scheme: HTTPS is always allowed, and HTTP too for local hosts — `localhost`, any `.localhost` or `.local` name, and loopback or private addresses. `*.example.com` matches any subdomain, but not `example.com` itself. An app origin such as `chrome-extension://abcdef` carries its scheme, having no host to match on.
Example:
```json
[  "example.com",  "*.example.com",  "localhost:3000"]
```

#### Response
200
application/json

Successful Response
hosts
string\[\]
required
Hosts allowed to embed this organization's checkout. An entry is a host and an optional port, without a scheme: HTTPS is always allowed, and HTTP too for local hosts — `localhost`, any `.localhost` or `.local` name, and loopback or private addresses. `*.example.com` matches any subdomain, but not `example.com` itself. An app origin such as `chrome-extension://abcdef` carries its scheme, having no host to match on.
