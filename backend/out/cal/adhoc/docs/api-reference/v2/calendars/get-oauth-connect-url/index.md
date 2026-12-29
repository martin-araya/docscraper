---
title: Get OAuth connect URL
source_url: https://cal.com/docs/api-reference/v2/calendars/get-oauth-connect-url
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.632320Z'
content_hash: f5145d0b75cfaa836437d38f9f8fe6129b4cce54dfd5b42b913efbe3e9227a98
breadcrumbs: []
parent: null
order: 50
license: null
---

# Get OAuth connect URL

> If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/calendars/{calendar}/connect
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
  /v2/calendars/{calendar}/connect:
    get:
      tags:
        - Calendars
      summary: Get OAuth connect URL
      description: >-
        If accessed using an OAuth access token, the `APPS_WRITE` scope is
        required.
      operationId: CalendarsController_redirect
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: calendar
          required: true
          in: path
          schema:
            enum:
              - office365
              - google
            type: string
        - name: isDryRun
          required: true
          in: query
          schema:
            type: boolean
        - name: redir
          required: false
          in: query
          description: Redirect URL after successful calendar authorization.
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
