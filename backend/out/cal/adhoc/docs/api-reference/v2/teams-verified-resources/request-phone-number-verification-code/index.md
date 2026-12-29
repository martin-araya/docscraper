---
title: Request phone number verification code
source_url: https://cal.com/docs/api-reference/v2/teams-verified-resources/request-phone-number-verification-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.938560Z'
content_hash: 9fad6773b8c3c54e50b41798d5a9faea46dbdca905db7069611e9292272dda93
breadcrumbs: []
parent: null
order: 459
license: null
---

# Request phone number verification code

> Sends a verification code to the phone number. Required membership role: `team admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/teams/{teamId}/verified-resources/phones/verification-code/request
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
  /v2/teams/{teamId}/verified-resources/phones/verification-code/request:
    post:
      tags:
        - Teams Verified Resources
      summary: Request phone number verification code
      description: >-
        Sends a verification code to the phone number. Required membership role:
        `team admin`. PBAC permission: `team.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.
        If accessed using an OAuth access token, the
        `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.
      operationId: TeamsVerifiedResourcesController_requestPhoneVerificationCode
      parameters:
        - name: teamId
          required: true
          in: path
          description: >-
            The team's uuid (preferred), its short-uuid (Flickr Base58) form, or
            its numeric id.
          schema:
            anyOf:
              - type: string
              - type: number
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
