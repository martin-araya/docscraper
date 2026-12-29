---
title: Get verified phone number by id
source_url: https://cal.com/docs/api-reference/v2/verified-resources/get-verified-phone-number-by-id
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.946374Z'
content_hash: 7012e941e70a3461d16a9066985ed6f8e6b71f98846760a7c95a2507c37cc1cb
breadcrumbs: []
parent: null
order: 473
license: null
---

# Get verified phone number by id

> If accessed using an OAuth access token, the `VERIFIED_RESOURCES_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/verified-resources/phones/{id}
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
  /v2/verified-resources/phones/{id}:
    get:
      tags:
        - Verified Resources
      summary: Get verified phone number by id
      description: >-
        If accessed using an OAuth access token, the `VERIFIED_RESOURCES_READ`
        scope is required.
      operationId: UserVerifiedResourcesController_getVerifiedPhoneById
      parameters:
        - name: id
          required: true
          in: path
          schema:
            type: number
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
                $ref: '#/components/schemas/UserVerifiedPhoneOutput'
        '404':
          description: Verified phone number not found
components:
  schemas:
    UserVerifiedPhoneOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/UserVerifiedPhoneOutputData'
      required:
        - status
        - data
    UserVerifiedPhoneOutputData:
      type: object
      properties:
        id:
          type: number
          description: The unique identifier for the verified email.
          example: 789
        phoneNumber:
          type: string
          description: The verified phone number.
          example: '+37255556666'
          format: phone
        userId:
          type: number
          description: The ID of the associated user, if applicable.
          example: 45
      required:
        - id
        - phoneNumber
        - userId

````
