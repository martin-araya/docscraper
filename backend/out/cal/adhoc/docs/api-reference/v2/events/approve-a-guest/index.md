---
title: Approve a guest
source_url: https://cal.com/docs/api-reference/v2/events/approve-a-guest
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.693662Z'
content_hash: 5e657018fd2c9cd2b03a389f7d9f1e589a8729c88e3b707149bd3b0bee792c46
breadcrumbs: []
parent: null
order: 132
license: null
---

# Approve a guest

> Approves one guest waiting for approval, as the roster's Approve does. On a free Event the guest gets a seat and `kind` is `confirmed`; when the Event is full the guest stays pending and `kind` is `event_full_offer_waitlist`. On a paid Event the guest is sent a payment request and `kind` is `payment_pending`. The Event must be published and not cancelled. The authenticated user must be the Event's owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/registrations/{registrationId}/approve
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
  /v2/events/{uuid}/registrations/{registrationId}/approve:
    post:
      tags:
        - Events
      summary: Approve a guest
      description: >-
        Approves one guest waiting for approval, as the roster's Approve does.
        On a free Event the guest gets a seat and `kind` is `confirmed`; when
        the Event is full the guest stays pending and `kind` is
        `event_full_offer_waitlist`. On a paid Event the guest is sent a payment
        request and `kind` is `payment_pending`. The Event must be published and
        not cancelled. The authenticated user must be the Event's owner, one of
        its hosts, an accepted co-host, or a member of the owning team. PBAC
        permission for team events: `calEvent.update`. If accessed using an
        OAuth access token, the `EVENT_WRITE` scope is required.
      operationId: EventRegistrationsController_approve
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
            Invalid Event or registration UUID, the Event is not open for
            registration, or the guest is not waiting for approval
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
