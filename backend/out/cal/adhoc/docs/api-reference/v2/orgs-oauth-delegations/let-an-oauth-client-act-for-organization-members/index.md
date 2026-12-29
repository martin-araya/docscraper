---
title: Let an OAuth client act for organization members
source_url: https://cal.com/docs/api-reference/v2/orgs-oauth-delegations/let-an-oauth-client-act-for-organization-members
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.797251Z'
content_hash: e8b237c2b8785e7a4790790b1ad75400812737b1902deeafaf990ede960a92e8
breadcrumbs: []
parent: null
order: 272
license: null
---

# Let an OAuth client act for organization members

> The client, which must be eligible (a confidential client owned by a member of the organization that Cal.com hasn't rejected), can then use the JWT bearer grant (RFC 7523) on `/v2/auth/oauth2/token` to get one-hour tokens acting as any plain member (no owner, admin or custom role in the organization or its sub-teams), within `scopes`. Granting the same client again replaces its scopes. The organization must be reviewed. Required membership role: `org admin`. PBAC permission: `oauthDelegation.create`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/oauth-delegations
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
  /v2/organizations/{orgId}/oauth-delegations:
    post:
      tags:
        - Orgs / OAuth Delegations
      summary: Let an OAuth client act for organization members
      description: >-
        The client, which must be eligible (a confidential client owned by a
        member of the organization that Cal.com hasn't rejected), can then use
        the JWT bearer grant (RFC 7523) on `/v2/auth/oauth2/token` to get
        one-hour tokens acting as any plain member (no owner, admin or custom
        role in the organization or its sub-teams), within `scopes`. Granting
        the same client again replaces its scopes. The organization must be
        reviewed. Required membership role: `org admin`. PBAC permission:
        `oauthDelegation.create`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsOAuthDelegationsController_grantDelegation
      parameters:
        - name: Authorization
          in: header
          description: >-
            For non-platform customers - value must be `Bearer <token>` where
            `<token>` is api key prefixed with cal_
          required: false
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/GrantOAuthDelegationInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OAuthDelegationResponseOutput'
components:
  schemas:
    GrantOAuthDelegationInput:
      type: object
      properties:
        clientId:
          type: string
          minLength: 1
          maxLength: 255
          example: 8f3c2b1a-client
          description: >-
            The OAuth client's id. Its owner must be a member of the
            organization.
        scopes:
          type: array
          minItems: 1
          items:
            type: string
            enum:
              - EVENT_TYPE_READ
              - EVENT_TYPE_WRITE
              - BOOKING_READ
              - BOOKING_WRITE
              - SCHEDULE_READ
              - SCHEDULE_WRITE
              - APPS_READ
              - APPS_WRITE
              - PROFILE_READ
              - PROFILE_WRITE
              - WEBHOOK_READ
              - WEBHOOK_WRITE
              - CALENDAR_READ
              - CALENDAR_WRITE
          example:
            - BOOKING_READ
            - EVENT_TYPE_READ
          description: >-
            What the client may do as each member. Member-level scopes only, and
            only scopes the client itself was registered with. Granting again
            replaces the scopes.
      required:
        - clientId
        - scopes
    OAuthDelegationResponseOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/OAuthDelegationOutput'
      required:
        - status
        - data
    OAuthDelegationOutput:
      type: object
      properties:
        id:
          type: string
          example: 4b6f3a52-9d0e-4f2a-8c1b-1e2d3c4b5a69
        clientId:
          type: string
          example: 8f3c2b1a-client
        scopes:
          example:
            - BOOKING_READ
            - EVENT_TYPE_READ
          type: array
          items:
            type: string
        createdAt:
          format: date-time
          type: string
          example: '2026-12-11T09:00:00.000Z'
        updatedAt:
          format: date-time
          type: string
          example: '2026-12-11T09:00:00.000Z'
      required:
        - id
        - clientId
        - scopes
        - createdAt
        - updatedAt

````
