---
title: Get all private links for a team event type
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-event-types-private-links/get-all-private-links-for-a-team-event-type
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.831594Z'
content_hash: 864473a0c373b52370432e44d2d71bded503bdd6dd0b84144b846e86c2841243
breadcrumbs: []
parent: null
order: 315
license: null
---

# Get all private links for a team event type

> If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/private-links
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
  /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/private-links:
    get:
      tags:
        - Orgs / Teams / Event Types / Private Links
      summary: Get all private links for a team event type
      description: >-
        If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_READ`
        scope is required.
      operationId: OrganizationsEventTypesPrivateLinksController_2024_09_04_getPrivateLinks
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to `2024-09-04`. Returns the full booking URL including
            org slug and event slug.
          required: true
          schema:
            type: string
            example: '2024-09-04'
            default: '2024-09-04'
        - name: Authorization
          in: header
          description: >-
            For non-platform customers - value must be `Bearer <token>` where
            `<token>` is api key prefixed with cal_
          required: false
          schema:
            type: string
        - name: x-cal-secret-key
          in: header
          description: For platform customers - OAuth client secret key
          required: false
          schema:
            type: string
        - name: x-cal-client-id
          in: header
          description: For platform customers - OAuth client ID
          required: false
          schema:
            type: string
        - name: eventTypeId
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
        - name: orgId
          required: true
          in: path
          schema:
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetPrivateLinksOutput'
components:
  schemas:
    GetPrivateLinksOutput:
      type: object
      properties:
        status:
          type: string
          description: Response status
          example: success
        data:
          type: array
          description: >-
            Array of private links for the event type (mix of time-based and
            usage-based)
          items:
            oneOf:
              - $ref: '#/components/schemas/TimeBasedPrivateLinkOutput'
                title: Time-Based Link
              - $ref: '#/components/schemas/UsageBasedPrivateLinkOutput'
                title: Usage-Based Link
      required:
        - status
        - data
    TimeBasedPrivateLinkOutput:
      type: object
      properties:
        linkId:
          type: string
          description: The private link ID
          example: abc123def456
        eventTypeId:
          type: number
          description: Event type ID this link belongs to
          example: 123
        isExpired:
          type: boolean
          description: Whether the link is currently expired
          example: false
        bookingUrl:
          type: string
          description: >-
            Full booking URL for this private link (deprecated endpoints return
            hash-only URL without event slug)
          format: uri
          example: https://cal.com/d/abc123def456
        expiresAt:
          type: string
          description: Expiration date for this time-based link
          format: date-time
          example: '2025-12-31T23:59:59.000Z'
      required:
        - linkId
        - eventTypeId
        - isExpired
        - bookingUrl
        - expiresAt
    UsageBasedPrivateLinkOutput:
      type: object
      properties:
        linkId:
          type: string
          description: The private link ID
          example: abc123def456
        eventTypeId:
          type: number
          description: Event type ID this link belongs to
          example: 123
        isExpired:
          type: boolean
          description: Whether the link is currently expired
          example: false
        bookingUrl:
          type: string
          description: >-
            Full booking URL for this private link (deprecated endpoints return
            hash-only URL without event slug)
          format: uri
          example: https://cal.com/d/abc123def456
        maxUsageCount:
          type: number
          description: Maximum number of times this link can be used
          example: 10
        usageCount:
          type: number
          description: Current usage count for this link
          example: 3
      required:
        - linkId
        - eventTypeId
        - isExpired
        - bookingUrl
        - maxUsageCount
        - usageCount

````
