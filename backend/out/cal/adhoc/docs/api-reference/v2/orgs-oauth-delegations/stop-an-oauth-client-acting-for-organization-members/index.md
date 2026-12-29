---
title: Stop an OAuth client acting for organization members
source_url: https://cal.com/docs/api-reference/v2/orgs-oauth-delegations/stop-an-oauth-client-acting-for-organization-members
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.798187Z'
content_hash: 32fc8dc7e942778f523481565d643bfd2794e27a51f1ed6fc3f5ff2ff77d0bfa
breadcrumbs: []
parent: null
order: 274
license: null
---

# Stop an OAuth client acting for organization members

> Tokens the client already obtained stop working within a minute. Required membership role: `org admin`. PBAC permission: `oauthDelegation.delete`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/oauth-delegations/{delegationId}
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
  /v2/organizations/{orgId}/oauth-delegations/{delegationId}:
    delete:
      tags:
        - Orgs / OAuth Delegations
      summary: Stop an OAuth client acting for organization members
      description: >-
        Tokens the client already obtained stop working within a minute.
        Required membership role: `org admin`. PBAC permission:
        `oauthDelegation.delete`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsOAuthDelegationsController_revokeDelegation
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
        - name: delegationId
          required: true
          in: path
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OAuthDelegationResponseOutput'
components:
  schemas:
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
