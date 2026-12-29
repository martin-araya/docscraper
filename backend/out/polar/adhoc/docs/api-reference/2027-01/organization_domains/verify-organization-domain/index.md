---
title: Verify Organization Domain - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organization_domains/verify-organization-domain
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:42.639641Z'
content_hash: 212403e6c6ec3cc66a94f443300d720e36348c4685d567ed9804939e316ca48a
breadcrumbs: []
parent: null
order: 713
license: null
---

Organizations

# Verify Organization Domain <a id="page-title"></a>

Verify a domain by looking up its DNS TXT record.
Adds the domain and its subdomains to the embed hosts. Once the organization
can take payments, Apple Pay and Google Pay work on them. DNS changes can
take a few minutes to propagate: retry on a 400. Verifying a verified domain
returns it unchanged.
**Scopes**: `organizations:write`
POST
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
/
verify
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.organization_domains.verify(
    '00000000-0000-4000-8000-000000000000',
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizationDomains.verify(
  "00000000-0000-4000-8000-000000000000",
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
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

	url := "https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify"

	req, _ := http.NewRequest("POST", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}/domains/{domain_id}/verify")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
400
403
404
409
422

```json
{
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "domain": "<string>",
  "verified_at": "2026-01-01T00:00:00.000000Z",
  "verification_record_name": "<string>",
  "verification_record_value": "<string>"
}
```

```json
{
  "error": "OrganizationDomainVerificationFailed",
  "detail": "<string>"
}
```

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
  "error": "OrganizationDomainVerifiedElsewhere",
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
200
application/json

Successful Response
created_at
string\<date-time\>
required
Creation timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
modified_at
string\<date-time\> | null
required
Last modification timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
id
string\<uuid4\>
required
The ID of the object.
domain
string
required
Domain name.
verified_at
string\<date-time\> | null
required
When Polar verified the domain. `null` while pending.
Example:
`"2026-01-01T00:00:00.000000Z"`
verification_record_name
string
required
Name of the DNS TXT record that proves ownership.
verification_record_value
string | null
required
Value of the DNS TXT record that proves ownership.
