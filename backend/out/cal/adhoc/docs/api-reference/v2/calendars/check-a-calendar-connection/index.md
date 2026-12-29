---
title: Check a calendar connection
source_url: https://cal.com/docs/api-reference/v2/calendars/check-a-calendar-connection
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.629296Z'
content_hash: 1ca841184fe22f749e41459e39bab400428715a44e6715081a4a014611152113
breadcrumbs: []
parent: null
order: 45
license: null
---

# Check a calendar connection

> If accessed using an OAuth access token, the `APPS_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/calendars/{calendar}/check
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
  /v2/calendars/{calendar}/check:
    get:
      tags:
        - Calendars
      summary: Check a calendar connection
      description: >-
        If accessed using an OAuth access token, the `APPS_READ` scope is
        required.
      operationId: CalendarsController_check
      parameters:
        - name: calendar
          required: true
          in: path
          schema:
            enum:
              - apple
              - google
              - office365
            type: string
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
