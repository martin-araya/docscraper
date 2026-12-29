---
title: benefit.created - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/benefit_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:03.540603Z'
content_hash: 9e83069699f971926dbfb2a094b3c08ad958b3e6af8dc401d595a4d84ff3aa29
breadcrumbs: []
parent: null
order: 563
license: null
---

Benefits

# benefit.created <a id="page-title"></a>

Sent when a new benefit is created.
**Discord & Slack support:** Basic
WEBHOOK
benefit.created
Example
```json
{
  "type": "benefit.created",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "id": "<string>",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "type": "custom",
    "description": "<string>",
    "selectable": true,
    "deletable": true,
    "is_deleted": true,
    "organization_id": "<string>",
    "metadata": {},
    "properties": {
      "note": "<string>"
    }
  }
}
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

#### Body
application/json

Sent when a new benefit is created.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"benefit.created"`
Example:
`"benefit.created"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
BenefitCustom · object
required
A benefit of type `custom`.
Use it to grant any kind of benefit that doesn't fit in the other types.
> **Show child attributes**

#### Response
200
application/json

Successful Response
