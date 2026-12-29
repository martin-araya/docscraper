---
title: Connect your conferencing application
source_url: https://cal.com/docs/api-reference/v2/conferencing/connect-your-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.636740Z'
content_hash: 92633d68adb5e5f02cec4a92c8fb015f2f42b392dd1516307a2eb3f510ae4866
breadcrumbs: []
parent: null
order: 56
license: null
---

# Connect your conferencing application

> Only `google-meet` can be connected this way, and only for a user who already has a valid Google Calendar connection. Zoom and Microsoft Teams require an OAuth handshake - start it with `GET /v2/conferencing/{app}/oauth/auth-url` instead. Walkthrough: https://cal.com/docs/api-reference/v2/conferencing-apps. If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/conferencing/{app}/connect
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
  /v2/conferencing/{app}/connect:
    post:
      tags:
        - Conferencing
      summary: Connect your conferencing application
      description: >-
        Only `google-meet` can be connected this way, and only for a user who
        already has a valid Google Calendar connection. Zoom and Microsoft Teams
        require an OAuth handshake - start it with `GET
        /v2/conferencing/{app}/oauth/auth-url` instead. Walkthrough:
        https://cal.com/docs/api-reference/v2/conferencing-apps. If accessed
        using an OAuth access token, the `APPS_WRITE` scope is required.
      operationId: ConferencingController_connect
      parameters:
        - name: app
          required: true
          in: path
          description: Conferencing application type
          schema:
            enum:
              - google-meet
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
                $ref: '#/components/schemas/ConferencingAppOutputResponseDto'
components:
  schemas:
    ConferencingAppOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
        data:
          $ref: '#/components/schemas/ConferencingAppsOutputDto'
      required:
        - status
        - data
    ConferencingAppsOutputDto:
      type: object
      properties:
        id:
          type: number
          description: Id of the conferencing app credentials
        type:
          type: string
          example: google_video
          description: Type of conferencing app
        userId:
          type: number
          description: Id of the user associated to the conferencing app
        invalid:
          type: boolean
          nullable: true
          example: true
          description: Whether if the connection is working or not.
      required:
        - id
        - type
        - userId

````
