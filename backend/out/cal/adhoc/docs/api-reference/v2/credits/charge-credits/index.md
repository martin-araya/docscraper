---
title: Charge credits
source_url: https://cal.com/docs/api-reference/v2/credits/charge-credits
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.647349Z'
content_hash: 1d6b5194b6561f14c5080576fb3cc3bc426b449b2bdbe5f3832596263355107f
breadcrumbs: []
parent: null
order: 75
license: null
---

# Charge credits

> Charge up to 10,000 credits with a covering balance. Team and organization charges require manageBilling permission. References are scoped to the caller; replays return charged: false and duplicate: true. Third-party OAuth tokens require the `CREDITS_WRITE` scope.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/credits/charge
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
  /v2/credits/charge:
    post:
      tags:
        - Credits
      summary: Charge credits
      description: >-
        Charge up to 10,000 credits with a covering balance. Team and
        organization charges require manageBilling permission. References are
        scoped to the caller; replays return charged: false and duplicate: true.
        Third-party OAuth tokens require the `CREDITS_WRITE` scope.
      operationId: CreditsController_chargeCredits
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ChargeCreditsInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
components:
  schemas:
    ChargeCreditsInput:
      type: object
      properties:
        credits:
          type: number
          minimum: 1
          maximum: 10000
          description: Number of credits to charge
          example: 5
        creditFor:
          enum:
            - SMS
            - CAL_AI_PHONE_CALL
            - AI_AGENT
          type: string
          description: What the credits are being charged for
          example: AI_AGENT
        externalRef:
          type: string
          minLength: 1
          maxLength: 255
          description: Unique external reference for idempotency
          example: agent-thread-123-1711432800000
      required:
        - credits
        - creditFor

````
