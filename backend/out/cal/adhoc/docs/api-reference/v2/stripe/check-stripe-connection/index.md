---
title: Check Stripe connection
source_url: https://cal.com/docs/api-reference/v2/stripe/check-stripe-connection
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.894709Z'
content_hash: f79edbfac6dfb2bcf842d60403612ad6a2ca0a81767406ce45c6fd9e30021ce5
breadcrumbs: []
parent: null
order: 409
license: null
---

# Check Stripe connection



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/stripe/check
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
  /v2/stripe/check:
    get:
      tags:
        - Stripe
      summary: Check Stripe connection
      operationId: StripeController_check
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
                $ref: '#/components/schemas/StripCredentialsCheckOutputResponseDto'
components:
  schemas:
    StripCredentialsCheckOutputResponseDto:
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
