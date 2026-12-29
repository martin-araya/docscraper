---
title: Request email verification code
source_url: https://cal.com/docs/api-reference/v2/verified-resources/request-email-verification-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.946840Z'
content_hash: 1e05022a202b68a6100892273501937722473cb063dac5649a5991e1aa236524
breadcrumbs: []
parent: null
order: 474
license: null
---

# Request email verification code

> Sends a verification code to the email. If accessed using an OAuth access token, the `VERIFIED_RESOURCES_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/verified-resources/emails/verification-code/request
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
  /v2/verified-resources/emails/verification-code/request:
    post:
      tags:
        - Verified Resources
      summary: Request email verification code
      description: >-
        Sends a verification code to the email. If accessed using an OAuth
        access token, the `VERIFIED_RESOURCES_WRITE` scope is required.
      operationId: UserVerifiedResourcesController_requestEmailVerificationCode
      parameters:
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
              $ref: '#/components/schemas/RequestEmailVerificationInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RequestEmailVerificationOutput'
components:
  schemas:
    RequestEmailVerificationInput:
      type: object
      properties:
        email:
          type: string
          format: email
          description: Email to verify.
          example: acme@example.com
      required:
        - email
    RequestEmailVerificationOutput:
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
