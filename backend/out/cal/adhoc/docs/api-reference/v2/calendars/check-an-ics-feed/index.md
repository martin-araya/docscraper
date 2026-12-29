---
title: Check an ICS feed
source_url: https://cal.com/docs/api-reference/v2/calendars/check-an-ics-feed
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.629840Z'
content_hash: e2271a225ad088c002c5bc902c17768b472d0e81c938d2c7df7a8062ca233698
breadcrumbs: []
parent: null
order: 46
license: null
---

# Check an ICS feed

> If accessed using an OAuth access token, the `APPS_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/calendars/ics-feed/check
openapi: 3.0.0
info:
  title: Cal.com API v2
  description: ''
  version: 1.0.0
  contact: {}
servers: []
security: []
tags: []
paths:
  /v2/calendars/ics-feed/check:
    get:
      tags:
        - Calendars
      summary: Check an ICS feed
      description: >-
        If accessed using an OAuth access token, the `APPS_READ` scope is
        required.
      operationId: CalendarsController_checkIcsFeed
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object

````
