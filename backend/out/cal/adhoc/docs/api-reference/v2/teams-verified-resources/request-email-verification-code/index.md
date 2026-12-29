---
title: Request email verification code
source_url: https://cal.com/docs/api-reference/v2/teams-verified-resources/request-email-verification-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.938108Z'
content_hash: f8143af5c9a50608f3cce1933e661b5a89d88fba6e37861b6ebaef132b6cef57
breadcrumbs: []
parent: null
order: 458
license: null
---

# Request email verification code

> Sends a verification code to the Email. Required membership role: `team admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/teams/{teamId}/verified-resources/emails/verification-code/request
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
  /v2/teams/{teamId}/verified-resources/emails/verification-code/request:
    post:
      tags:
        - Teams Verified Resources
      summary: Request email verification code
      description: >-
        Sends a verification code to the Email. Required membership role: `team
        admin`. PBAC permission: `team.update`. Learn more about API access
        control at https://cal.com/docs/api-reference/v2/access-control. If
        accessed using an OAuth access token, the
        `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.
      operationId: TeamsVerifiedResourcesController_requestEmailVerificationCode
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
