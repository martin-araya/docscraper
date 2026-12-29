---
title: benefit.updated - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefit_updated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:27.343383Z'
content_hash: bba9a10b019be7a0b5ada28a3fd94c2fcc517c67867f597eec13ddb0bbf786bb
breadcrumbs: []
parent: null
order: 797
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
    "external_id": "ext_1337",
    "metadata": {},
    "catalog_id": "<string>",
    "is_current": true,
    "properties": {
      "note": "<string>"
    }
  },
  "event_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a"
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
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
