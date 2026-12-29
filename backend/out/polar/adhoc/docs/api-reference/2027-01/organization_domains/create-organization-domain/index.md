---
title: Create Organization Domain - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organization_domains/create-organization-domain
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:55.560295Z'
content_hash: 634c948706c66e8235b70ebd9ba964914523bbf4ced519b2b15d22246fe7ef70
breadcrumbs: []
parent: null
order: 712
license: null
---

Organizations

# Create Organization Domain <a id="page-title"></a>

Add a domain to an organization, pending verification.
Add a DNS TXT record with the returned `verification_record_name` and
`verification_record_value`, then verify the domain.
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
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.organization_domains.create(
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    domain='example.com',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizationDomains.create(
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  {
    "domain": "example.com"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/organizations/{id}/domains/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "domain": "example.com"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({domain: 'example.com'})
};

fetch('https://api.polar.sh/v1/organizations/{id}/domains/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/{id}/domains/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'domain' => 'example.com'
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

	url := "https://api.polar.sh/v1/organizations/{id}/domains/"

	payload := strings.NewReader("{\n  \"domain\": \"example.com\"\n}")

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
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/organizations/{id}/domains/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"domain\": \"example.com\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}/domains/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"domain\": \"example.com\"\n}"

response = http.request(request)
puts response.read_body
```
201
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
  "error": "OrganizationDomainAlreadyExists",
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
domain
string
required

Domain name, without scheme or path.
Example:
`"example.com"`
#### Response
201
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
