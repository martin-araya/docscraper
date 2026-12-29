---
title: Save Apple calendar credentials
source_url: https://cal.com/docs/api-reference/v2/calendars/save-apple-calendar-credentials
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.633669Z'
content_hash: 6f2e7b628284601d31f8541eb04cc6c5c2ea438746cd79e015bcc763f62c10e7
breadcrumbs: []
parent: null
order: 52
license: null
---

# Save Apple calendar credentials

> If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/calendars/{calendar}/credentials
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
  /v2/calendars/{calendar}/credentials:
    post:
      tags:
        - Calendars
      summary: Save Apple calendar credentials
      description: >-
        If accessed using an OAuth access token, the `APPS_WRITE` scope is
        required.
      operationId: CalendarsController_syncCredentials
      parameters:
        - name: calendar
          required: true
          in: path
          schema:
            enum:
              - apple
            type: string
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateCalendarCredentialsInput'
      responses:
        '201':
          description: ''
components:
  schemas:
    CreateCalendarCredentialsInput:
      type: object
      properties:
        username:
          type: string
          minLength: 1
        password:
          type: string
          minLength: 1
      required:
        - username
        - password

````
