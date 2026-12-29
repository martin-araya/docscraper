---
title: Request phone number verification code
source_url: https://cal.com/docs/api-reference/v2/verified-resources/request-phone-number-verification-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.947253Z'
content_hash: 61e7f6e3c47e5b16fbd450e43c4ba75bb75d601415ada32cba6fbcfd182e03a3
breadcrumbs: []
parent: null
order: 475
license: null
---

# Request phone number verification code

> Sends a verification code to the phone number. If accessed using an OAuth access token, the `VERIFIED_RESOURCES_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/verified-resources/phones/verification-code/request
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
  /v2/verified-resources/phones/verification-code/request:
    post:
      tags:
        - Verified Resources
      summary: Request phone number verification code
      description: >-
        Sends a verification code to the phone number. If accessed using an
        OAuth access token, the `VERIFIED_RESOURCES_WRITE` scope is required.
      operationId: UserVerifiedResourcesController_requestPhoneVerificationCode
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
              $ref: '#/components/schemas/RequestPhoneVerificationInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RequestPhoneVerificationOutput'
components:
  schemas:
    RequestPhoneVerificationInput:
      type: object
      properties:
        phone:
          type: string
          description: Phone number to verify.
          example: +372 5555 6666
      required:
        - phone
    RequestPhoneVerificationOutput:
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
