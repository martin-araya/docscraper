---
title: List the OAuth clients allowed to act for organization members
source_url: https://cal.com/docs/api-reference/v2/orgs-oauth-delegations/list-the-oauth-clients-allowed-to-act-for-organization-members
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.797668Z'
content_hash: d53bc3aae6fe9939a5b56ba54576d13245d355b294bd3dcd925c1ba757afec7f
breadcrumbs: []
parent: null
order: 273
license: null
---

# List the OAuth clients allowed to act for organization members

> Required membership role: `org admin`. PBAC permission: `oauthDelegation.read`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/oauth-delegations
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
    get:
      tags:
        - Orgs / OAuth Delegations
      summary: List the OAuth clients allowed to act for organization members
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `oauthDelegation.read`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsOAuthDelegationsController_listDelegations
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
        - name: take
          required: false
          in: query
          description: Maximum number of items to return
          schema:
            minimum: 1
            maximum: 250
            default: 250
            example: 25
            type: number
        - name: skip
          required: false
          in: query
          description: Number of items to skip
          schema:
            minimum: 0
            default: 0
            example: 0
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OAuthDelegationsResponseOutput'
components:
  schemas:
    OAuthDelegationsResponseOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: array
          items:
            $ref: '#/components/schemas/OAuthDelegationWithClientOutput'
        pagination:
          $ref: '#/components/schemas/PaginationMetaDto'
      required:
        - status
        - data
        - pagination
    OAuthDelegationWithClientOutput:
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
        clientName:
          type: string
          example: Agency Sync
      required:
        - id
        - clientId
        - scopes
        - createdAt
        - updatedAt
        - clientName
    PaginationMetaDto:
      type: object
      properties:
        totalItems:
          type: number
          minimum: 0
          description: >-
            The total number of items available across all pages, matching the
            query criteria.
          example: 123
        remainingItems:
          type: number
          minimum: 0
          description: >-
            The number of items remaining to be fetched *after* the current
            page. Calculated as: `totalItems - (skip + itemsPerPage)`.
          example: 103
        returnedItems:
          type: number
          minimum: 0
          description: The number of items returned in the current page.
          example: 10
        itemsPerPage:
          type: number
          minimum: 1
          description: The maximum number of items requested per page.
          example: 10
        currentPage:
          type: number
          minimum: 1
          description: The current page number being returned.
          example: 2
        totalPages:
          type: number
          minimum: 0
          description: The total number of pages available.
          example: 13
        hasNextPage:
          type: boolean
          description: >-
            Indicates if there is a subsequent page available after the current
            one.
          example: true
        hasPreviousPage:
          type: boolean
          description: >-
            Indicates if there is a preceding page available before the current
            one.
          example: true
      required:
        - totalItems
        - remainingItems
        - returnedItems
        - itemsPerPage
        - currentPage
        - totalPages
        - hasNextPage
        - hasPreviousPage

````
