---
title: Delete Organization Domain - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organization_domains/delete-organization-domain
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:38.299520Z'
content_hash: 1b41d03e404c00354a94e6572dbdca0b4891dc1f92439d1d36e04729bfce1e57
breadcrumbs: []
parent: null
order: 714
license: null
---

Organizations

# Delete Organization Domain <a id="page-title"></a>

Remove a domain from an organization.
Apple Pay and Google Pay stop on its hosts. The domain stays in the embed
hosts.
**Scopes**: `organizations:write`
DELETE
/
v1
/
organizations
/
{id}
/
domains
/
{domain_id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

polar.organization_domains.delete(
    '00000000-0000-4000-8000-000000000000',
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

await polar.organizationDomains.delete(
  "00000000-0000-4000-8000-000000000000",
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
);
```

```bash
curl --request DELETE \
  --url https://api.polar.sh/v1/organizations/{id}/domains/{domain_id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'DELETE', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}",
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

	url := "https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}"

	req, _ := http.NewRequest("DELETE", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.delete("https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Delete.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
403
404
409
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
  "error": "OrganizationDomainRequiredBySSO",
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
domain_id
string\<uuid\>
required
id
string\<uuid4\>
required

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Response
204

Successful Response
