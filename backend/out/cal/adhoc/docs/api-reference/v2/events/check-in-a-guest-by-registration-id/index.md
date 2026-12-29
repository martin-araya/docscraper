---
title: Check in a guest by registration id
source_url: https://cal.com/docs/api-reference/v2/events/check-in-a-guest-by-registration-id
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.696467Z'
content_hash: 28b294afac3cc78d1e30ece887272658464629e177e1307b2c1fbf23d3ef5224
breadcrumbs: []
parent: null
order: 137
license: null
---

# Check in a guest by registration id

> Records a door check-in for one registration, the roster's manual tap (no QR involved). Same access as approving/declining guests — an external co-host may also work the door. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/registrations/{registrationId}/check-in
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
  /v2/events/{uuid}/registrations/{registrationId}/check-in:
    post:
      tags:
        - Events
      summary: Check in a guest by registration id
      description: >-
        Records a door check-in for one registration, the roster's manual tap
        (no QR involved). Same access as approving/declining guests — an
        external co-host may also work the door. PBAC permission for team
        events: `calEvent.update`. If accessed using an OAuth access token, the
        `EVENT_WRITE` scope is required.
      operationId: EventRegistrationsController_checkInById
      parameters:
        - name: registrationId
          required: true
          in: path
          schema:
            type: string
        - name: uuid
          required: true
          in: path
          description: >-
            Event UUID. Accepts the canonical UUID (e.g.
            `018ff5cd-6dc4-7d57-bcbc-374702ca8b38`) or its short-uuid (Flickr
            Base58) form (e.g. `1cbZYoAFoJdwqN4tixezd5`).
          schema:
            type: string
            format: uuid
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CheckInOutcomeOutputResponseDto'
        '400':
          description: Invalid Event or registration UUID, or check-in is closed
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or registration not found
        '429':
          description: Rate limit exceeded
components:
  schemas:
    CheckInOutcomeOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/CheckInOutcomeOutputDto'
      required:
        - status
        - data
    CheckInOutcomeOutputDto:
      type: object
      properties:
        kind:
          enum:
            - checked_in
            - already_checked_in
            - not_confirmed
          type: string
        registration:
          $ref: '#/components/schemas/RegistrationOutputDto'
        checkedInAt:
          format: date-time
          type: string
          description: Set only when `kind` is `already_checked_in`.
        status:
          enum:
            - PENDING_APPROVAL
            - WAITLISTED
            - PENDING_PAYMENT
            - PENDING_CONFIRMATION
            - OFFER_EXPIRED
            - CONFIRMED
            - DECLINED
            - CANCELLED
            - RESERVED
          type: string
          description: Set only when `kind` is `not_confirmed`.
      required:
        - kind
    RegistrationOutputDto:
      type: object
      properties:
        id:
          type: string
          description: Unique identifier of the registration.
        name:
          type: string
        email:
          type: string
        phoneNumber:
          type: string
          nullable: true
        status:
          enum:
            - PENDING_APPROVAL
            - WAITLISTED
            - PENDING_PAYMENT
            - PENDING_CONFIRMATION
            - OFFER_EXPIRED
            - CONFIRMED
            - DECLINED
            - CANCELLED
            - RESERVED
          type: string
        rsvpResponse:
          enum:
            - 'YES'
            - 'NO'
            - MAYBE
          type: string
        responses:
          type: object
          nullable: true
          description: Registration-form answers.
        locationId:
          type: string
          nullable: true
        createdAt:
          format: date-time
          type: string
        checkedInAt:
          format: date-time
          type: string
          nullable: true
          description: When a door check-in was recorded.
        checkedInByUserId:
          type: number
          nullable: true
          description: Host who recorded the door check-in.
        sessionId:
          type: string
          format: uuid
          description: >-
            Series only: the session this guest registered for. Left out for a
            single Event's guests.
      required:
        - id
        - name
        - email
        - status
        - rsvpResponse
        - createdAt

````
