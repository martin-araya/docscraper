---
title: Request email verification code
source_url: https://cal.com/docs/api-reference/v2/organization-team-verified-resources/request-email-verification-code
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.769508Z'
content_hash: 82289f2f5ec2e7a0635465a656c7d9cb0b7dc84f9e2429c0f4b9b232b2755b46
breadcrumbs: []
parent: null
order: 231
license: null
---

# Request email verification code

> Sends a verification code to the email. Required membership role: `team admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/teams/{teamId}/verified-resources/emails/verification-code/request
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
  /v2/organizations/{orgId}/teams/{teamId}/verified-resources/emails/verification-code/request:
    post:
      tags:
        - Organization Team Verified Resources
      summary: Request email verification code
      description: >-
        Sends a verification code to the email. Required membership role: `team
        admin`. PBAC permission: `team.update`. Learn more about API access
        control at https://cal.com/docs/api-reference/v2/access-control. If
        accessed using an OAuth access token, the
        `TEAM_VERIFIED_RESOURCES_WRITE` scope is required.
      operationId: OrgTeamsVerifiedResourcesController_requestEmailVerificationCode
      parameters:
        - name: orgId
          required: true
          in: path
          schema:
            type: number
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
