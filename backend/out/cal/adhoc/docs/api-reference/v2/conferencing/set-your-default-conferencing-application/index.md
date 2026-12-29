---
title: Set your default conferencing application
source_url: https://cal.com/docs/api-reference/v2/conferencing/set-your-default-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.638607Z'
content_hash: 26eaaae232ea1e255793210eef9889952304a36a660196c66df8ee30c0b790a9
breadcrumbs: []
parent: null
order: 61
license: null
---

# Set your default conferencing application

> If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/conferencing/{app}/default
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
  /v2/conferencing/{app}/default:
    post:
      tags:
        - Conferencing
      summary: Set your default conferencing application
      description: >-
        If accessed using an OAuth access token, the `APPS_WRITE` scope is
        required.
      operationId: ConferencingController_default
      parameters:
        - name: app
          required: true
          in: path
          description: Conferencing application type
          schema:
            enum:
              - google-meet
              - zoom
              - msteams
              - daily-video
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
                $ref: >-
                  #/components/schemas/SetDefaultConferencingAppOutputResponseDto
components:
  schemas:
    SetDefaultConferencingAppOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
      required:
        - status

````
