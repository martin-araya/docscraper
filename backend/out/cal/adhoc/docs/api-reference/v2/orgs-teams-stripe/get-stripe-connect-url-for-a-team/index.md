---
title: Get Stripe connect URL for a team
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-stripe/get-stripe-connect-url-for-a-team
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.853878Z'
content_hash: b44b4529fa48ef249bd56914fa29a7c540cb3fe5463f9d1f189eed44d26e58f2
breadcrumbs: []
parent: null
order: 344
license: null
---

# Get Stripe connect URL for a team

> Required membership role: `team admin`. PBAC permission: `organization.manageBilling`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/stripe/connect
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
  /v2/organizations/{orgId}/teams/{teamId}/stripe/connect:
    get:
      tags:
        - Orgs / Teams / Stripe
      summary: Get Stripe connect URL for a team
      description: >-
        Required membership role: `team admin`. PBAC permission:
        `organization.manageBilling`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsStripeController_getTeamStripeConnectUrl
      parameters:
        - name: Authorization
          required: true
          in: header
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: returnTo
          required: true
          in: query
          schema:
            type: string
        - name: onErrorReturnTo
          required: true
          in: query
          schema:
            type: string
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
