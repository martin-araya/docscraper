---
title: Decline a guest
source_url: https://cal.com/docs/api-reference/v2/events/decline-a-guest
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.700266Z'
content_hash: 7dc67d5130682680e3c30c12d92e7cdc4d296450ac4a0cf611ae0e5ff4e681c5
breadcrumbs: []
parent: null
order: 142
license: null
---

# Decline a guest

> Declines one guest waiting for approval or on the waitlist, as the roster's Decline does, and emails them. `kind` is `declined`. A guest can be declined even when the Event is cancelled. The authenticated user must be the Event's owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/registrations/{registrationId}/decline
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
  /v2/events/{uuid}/registrations/{registrationId}/decline:
    post:
      tags:
        - Events
      summary: Decline a guest
      description: >-
        Declines one guest waiting for approval or on the waitlist, as the
        roster's Decline does, and emails them. `kind` is `declined`. A guest
        can be declined even when the Event is cancelled. The authenticated user
        must be the Event's owner, one of its hosts, an accepted co-host, or a
        member of the owning team. PBAC permission for team events:
        `calEvent.update`. If accessed using an OAuth access token, the
        `EVENT_WRITE` scope is required.
      operationId: EventRegistrationsController_decline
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
                $ref: >-
                  #/components/schemas/RegistrationDecisionOutcomeOutputResponseDto
        '400':
          description: >-
            Invalid Event or registration UUID, or the guest is not waiting for
            approval or on the waitlist
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or registration not found
components:
  schemas:
    RegistrationDecisionOutcomeOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/RegistrationDecisionOutcomeOutputDto'
      required:
        - status
        - data
    RegistrationDecisionOutcomeOutputDto:
      type: object
      properties:
        kind:
          enum:
            - confirmed
            - payment_pending
            - declined
            - waitlisted
            - event_full_offer_waitlist
          type: string
          description: >-
            `confirmed` when the guest got a seat. `payment_pending` when a paid
            Event sent the guest a payment request; the guest is confirmed once
            they pay. `event_full_offer_waitlist` when the Event is full; the
            guest stays pending. `declined` when the guest was declined.
        registration:
          $ref: '#/components/schemas/RegistrationOutputDto'
      required:
        - kind
        - registration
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
