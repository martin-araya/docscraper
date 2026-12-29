---
title: Check team Stripe connection
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-stripe/check-team-stripe-connection
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.853493Z'
content_hash: c3ac8f7bc4eaa7aeb0943085c4f1f0b705ee3dd8f7f174eed830c57eaaaa0ed6
breadcrumbs: []
parent: null
order: 343
license: null
---

# Check team Stripe connection

> Required membership role: `team admin`. PBAC permission: `organization.manageBilling`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/stripe/check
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
  /v2/organizations/{orgId}/teams/{teamId}/stripe/check:
    get:
      tags:
        - Orgs / Teams / Stripe
      summary: Check team Stripe connection
      description: >-
        Required membership role: `team admin`. PBAC permission:
        `organization.manageBilling`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsStripeController_checkTeamStripeConnection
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
