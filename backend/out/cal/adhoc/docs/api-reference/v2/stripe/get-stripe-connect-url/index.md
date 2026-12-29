---
title: Get Stripe connect URL
source_url: https://cal.com/docs/api-reference/v2/stripe/get-stripe-connect-url
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.895161Z'
content_hash: b7d7618c577182a97faa785cdca7dc457c0dafbfebf82cbb6a2252614c060884
breadcrumbs: []
parent: null
order: 410
license: null
---

# Get Stripe connect URL



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/stripe/connect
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
  /v2/stripe/connect:
    get:
      tags:
        - Stripe
      summary: Get Stripe connect URL
      operationId: StripeController_redirect
      parameters:
        - name: Authorization
          required: true
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_ or managed user access token
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/StripConnectOutputResponseDto'
components:
  schemas:
    StripConnectOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/StripConnectOutputDto'
      required:
        - status
        - data
    StripConnectOutputDto:
      type: object
      properties:
        authUrl:
          type: string
      required:
        - authUrl

````
