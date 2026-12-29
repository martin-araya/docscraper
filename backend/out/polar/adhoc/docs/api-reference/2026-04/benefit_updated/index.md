---
title: benefit.updated - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/benefit_updated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:49.391295Z'
content_hash: 919cc4c7ce6e092fadbd701213d7931249a500d61758235272f37ea2e34c9f50
breadcrumbs: []
parent: null
order: 343
license: null
---

Benefits

# benefit.updated <a id="page-title"></a>

Sent when a benefit is updated.
**Discord & Slack support:** Basic
WEBHOOK
benefit.updated
Example
```json
{
  "type": "benefit.updated",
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

Sent when a benefit is updated.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"benefit.updated"`
Example:
`"benefit.updated"`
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
