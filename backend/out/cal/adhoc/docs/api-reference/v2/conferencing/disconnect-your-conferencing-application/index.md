---
title: Disconnect your conferencing application
source_url: https://cal.com/docs/api-reference/v2/conferencing/disconnect-your-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.637091Z'
content_hash: a5b1380de77e20d0431b9bbfa31f9ef4679664659692945488c5d15d4b6f3eb0
breadcrumbs: []
parent: null
order: 57
license: null
---

# Disconnect your conferencing application

> If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/conferencing/{app}/disconnect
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
  /v2/conferencing/{app}/disconnect:
    delete:
      tags:
        - Conferencing
      summary: Disconnect your conferencing application
      description: >-
        If accessed using an OAuth access token, the `APPS_WRITE` scope is
        required.
      operationId: ConferencingController_disconnect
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
                  #/components/schemas/DisconnectConferencingAppOutputResponseDto
components:
  schemas:
    DisconnectConferencingAppOutputResponseDto:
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
