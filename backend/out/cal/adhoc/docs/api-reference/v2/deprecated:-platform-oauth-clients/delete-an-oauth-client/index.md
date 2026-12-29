---
title: Delete an OAuth client
source_url: https://cal.com/docs/api-reference/v2/deprecated:-platform-oauth-clients/delete-an-oauth-client
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.654590Z'
content_hash: e2b62283397b6f7692bf0b53216f5d0b205ea8b2b9ad76ccbcaf13b455d6e582
breadcrumbs: []
parent: null
order: 85
license: null
---

# Delete an OAuth client

> <Warning>These endpoints are deprecated and will be removed in the future.</Warning>



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/oauth-clients/{clientId}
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
  /v2/oauth-clients/{clientId}:
    delete:
      tags:
        - 'Deprecated: Platform OAuth Clients'
      summary: Delete an OAuth client
      description: >-
        <Warning>These endpoints are deprecated and will be removed in the
        future.</Warning>
      operationId: OAuthClientsController_deleteOAuthClient
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: clientId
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
                $ref: '#/components/schemas/GetOAuthClientResponseDto'
components:
  schemas:
    GetOAuthClientResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/PlatformOAuthClientDto'
      required:
        - status
        - data
    PlatformOAuthClientDto:
      type: object
      properties:
        id:
          type: string
          example: clsx38nbl0001vkhlwin9fmt0
        name:
          type: string
          example: MyClient
        secret:
          type: string
          example: secretValue
        permissions:
          type: array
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
          description: Array of permission keys like ["BOOKING_READ", "BOOKING_WRITE"]
          example:
            - BOOKING_READ
            - BOOKING_WRITE
        logo:
          type: string
          nullable: true
          example: https://example.com/logo.png
        redirectUris:
          example:
            - https://example.com/callback
          type: array
          items:
            type: string
        organizationId:
          type: number
          example: 1
        createdAt:
          format: date-time
          type: string
          example: '2024-03-23T08:33:21.851Z'
        areEmailsEnabled:
          type: boolean
          example: true
        areDefaultEventTypesEnabled:
          type: boolean
          example: true
          description: >-
            If enabled, when creating a managed user the managed user will have
            4 default event types: 30 and 60 minutes without Cal video, 30 and
            60 minutes with Cal video. Leave this disabled if you want to create
            a managed user and then manually create event types for the user.
        areCalendarEventsEnabled:
          type: boolean
          example: true
          description: >-
            If true and if managed user has calendar connected, calendar events
            will be created. Disable it if you manually create calendar events.
            Default to true.
        bookingRedirectUri:
          type: string
          format: uri
          example: https://example.com/booking-redirect
        bookingCancelRedirectUri:
          type: string
          format: uri
          example: https://example.com/booking-cancel
        bookingRescheduleRedirectUri:
          type: string
          format: uri
          example: https://example.com/booking-reschedule
      required:
        - id
        - name
        - secret
        - permissions
        - redirectUris
        - organizationId
        - createdAt
        - areEmailsEnabled
        - areDefaultEventTypesEnabled
        - areCalendarEventsEnabled

````
