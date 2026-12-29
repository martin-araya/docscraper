---
title: Verify email with code
source_url: https://cal.com/docs/api-reference/v2/bookings--email-verification/verify-email-with-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.603673Z'
content_hash: 1d0cb880c84195b063cfe6a40ca6fea49341c685fe86d2226aa6464e696c4d0d
breadcrumbs: []
parent: null
order: 9
license: null
---

# Verify email with code

> Verifies an email address using the one-time code that was previously sent.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/bookings/verification/email/verify-code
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
  /v2/bookings/verification/email/verify-code:
    post:
      tags:
        - Bookings - Email Verification
      summary: Verify email with code
      description: >-
        Verifies an email address using the one-time code that was previously
        sent.
      operationId: BookingsVerificationController_verifyEmailCode
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/VerifyEmailCodeInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VerifyEmailCodeOutput'
components:
  schemas:
    VerifyEmailCodeInput:
      type: object
      properties:
        email:
          type: string
          format: email
          example: user@example.com
        code:
          type: string
          example: '123456'
      required:
        - email
        - code
    VerifyEmailCodeOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/VerifyEmailCodeData'
      required:
        - status
        - data
    VerifyEmailCodeData:
      type: object
      properties:
        verified:
          type: boolean
          example: true
      required:
        - verified

````
