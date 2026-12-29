---
title: Undo a guest's check-in
source_url: https://cal.com/docs/api-reference/v2/events/undo-a-guests-check-in
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.717448Z'
content_hash: 02b623e10ab2ffcfdaaaa726d62b3e944523144a6d75a29db1287621e1660c8e
breadcrumbs: []
parent: null
order: 166
license: null
---

# Undo a guest's check-in

> Clears a mistaken door check-in. Idempotent: undoing an unchecked registration is a no-op report. Not gated by the event's check-in window — undo corrects the host's own record rather than recording attendance. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/events/{uuid}/registrations/{registrationId}/check-in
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
    delete:
      tags:
        - Events
      summary: Undo a guest's check-in
      description: >-
        Clears a mistaken door check-in. Idempotent: undoing an unchecked
        registration is a no-op report. Not gated by the event's check-in window
        — undo corrects the host's own record rather than recording attendance.
        PBAC permission for team events: `calEvent.update`. If accessed using an
        OAuth access token, the `EVENT_WRITE` scope is required.
      operationId: EventRegistrationsController_undoCheckIn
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
                $ref: '#/components/schemas/UndoCheckInOutcomeOutputResponseDto'
        '400':
          description: Invalid Event or registration UUID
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
    UndoCheckInOutcomeOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/UndoCheckInOutcomeOutputDto'
      required:
        - status
        - data
    UndoCheckInOutcomeOutputDto:
      type: object
      properties:
        kind:
          enum:
            - undone
            - not_checked_in
          type: string
        registration:
          $ref: '#/components/schemas/RegistrationOutputDto'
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
