---
title: Get Authenticated Portal User - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/get-authenticated-portal-user
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:48.324857Z'
content_hash: 25e3cead2563c1947fa35c46be373b2e3a85ef4dd3356cb43b9364622609c214
breadcrumbs: []
parent: null
order: 725
license: null
---

Sessions

# Get Authenticated Portal User <a id="page-title"></a>

Get information about the currently authenticated portal user.
**Scopes**: `customer_portal:read` `customer_portal:write`
GET
/
v1
/
customer-portal
/
customer-session
/
user
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_portal.customer_session.get_authenticated_user()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerPortal.customerSession.getAuthenticatedUser();
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-portal/customer-session/user \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/customer-session/user', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/customer-session/user",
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

	url := "https://api.polar.sh/v1/customer-portal/customer-session/user"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/customer-session/user")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/customer-session/user")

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
  "type": "<string>",
  "name": "<string>",
  "email": "<string>",
  "customer_id": "<string>",
  "member_id": "<string>",
  "role": "<string>"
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
Information about the authenticated portal user.
type
string
required
Type of authenticated user: 'customer' or 'member'
name
string | null
required
User's name, if available.
email
string
required
User's email address.
customer_id
string\<uuid4\>
required
Associated customer ID.
member_id
string\<uuid4\> | null
Member ID. Only set for members.
role
string | null
Member role (owner, billing\_manager, member). Only set for members.
