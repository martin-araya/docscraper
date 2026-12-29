---
title: Get all webhooks
source_url: https://cal.com/docs/api-reference/v2/deprecated:-platform-webhooks/get-all-webhooks
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.660379Z'
content_hash: 7bd8d4a96744619d96b81a6f4ca71aadbbac2e28d4933d9ec4eabfcb91d04eb3
breadcrumbs: []
parent: null
order: 93
license: null
---

# Get all webhooks

> <Warning>These endpoints are deprecated and will be removed in the future.</Warning>



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/oauth-clients/{clientId}/webhooks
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
  /v2/oauth-clients/{clientId}/webhooks:
    get:
      tags:
        - 'Deprecated: Platform / Webhooks'
      summary: Get all webhooks
      description: >-
        <Warning>These endpoints are deprecated and will be removed in the
        future.</Warning>
      operationId: OAuthClientWebhooksController_getOAuthClientWebhooks
      parameters:
        - name: x-cal-secret-key
          in: header
          description: OAuth client secret key
          required: true
          schema:
            type: string
        - name: clientId
          required: true
          in: path
          schema:
            type: string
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
                $ref: '#/components/schemas/OAuthClientWebhooksOutputResponseDto'
components:
  schemas:
    OAuthClientWebhooksOutputResponseDto:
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
            $ref: '#/components/schemas/OAuthClientWebhookOutputDto'
      required:
        - status
        - data
    OAuthClientWebhookOutputDto:
      type: object
      properties:
        payloadTemplate:
          type: string
          description: >-
            The template of the payload that will be sent to the subscriberUrl,
            check cal.com/help/webhooks for more information
          example: >-
            {"content":"A new event has been
            scheduled","type":"{{type}}","name":"{{title}}","organizer":"{{organizer.name}}","booker":"{{attendees.0.name}}"}
        triggers:
          type: array
          items:
            type: string
            enum:
              - BOOKING_CREATED
              - BOOKING_PAYMENT_INITIATED
              - BOOKING_PAID
              - BOOKING_RESCHEDULED
              - BOOKING_REQUESTED
              - BOOKING_CANCELLED
              - BOOKING_REJECTED
              - BOOKING_SEAT_REJECTED
              - BOOKING_NO_SHOW_UPDATED
              - BOOKING_LOCATION_UPDATED
              - BOOKING_TITLE_UPDATED
              - BOOKING_REASSIGNED
              - BOOKING_SEAT_ACCEPTED
              - FORM_SUBMITTED
              - MEETING_ENDED
              - MEETING_STARTED
              - RECORDING_READY
              - INSTANT_MEETING
              - INSTANT_MEETING_ACCEPTED
              - RECORDING_TRANSCRIPTION_GENERATED
              - OOO_CREATED
              - AFTER_HOSTS_CAL_VIDEO_NO_SHOW
              - AFTER_GUESTS_CAL_VIDEO_NO_SHOW
              - FORM_SUBMITTED_NO_EVENT
              - ROUTING_FORM_FALLBACK_HIT
              - DELEGATION_CREDENTIAL_ERROR
              - WRONG_ASSIGNMENT_REPORT
              - DELEGATION_CREDENTIAL_SECRET_ROTATION_FAILED
              - DELEGATION_CREDENTIAL_ROTATION_REQUIRED
              - DELEGATION_CREDENTIAL_SECRET_ROTATED
              - CALENDAR_ENTRY_REJECTED
              - CAL_EVENT_REGISTRATION_REQUESTED
              - CAL_EVENT_REGISTRATION_CONFIRMED
              - CAL_EVENT_REGISTRATION_WAITLISTED
              - CAL_EVENT_REGISTRATION_DECLINED
              - CAL_EVENT_REGISTRATION_CANCELLED
              - SEQUENCE_BOOKING_CREATED
        customHeaders:
          description: >-
            Static headers sent on every delivery. Values are always redacted as
            `"***"`.
          type: array
          items:
            $ref: '#/components/schemas/WebhookCustomHeaderOutputDto'
        time:
          type: number
          description: >-
            How long after the booking start time the no-show triggers are
            evaluated
          example: 5
        timeUnit:
          enum:
            - DAY
            - HOUR
            - MINUTE
          type: string
          description: The unit of the no-show time value
          example: MINUTE
        version:
          enum:
            - '2021-10-20'
            - '2026-07-27'
          type: string
          description: >-
            The payload format version of the webhook. Version 2026-07-27 adds
            generated ICS calendar content (`attendeeIcsContent`,
            `organizerIcsContent`) to BOOKING_CREATED, BOOKING_RESCHEDULED,
            BOOKING_CANCELLED, BOOKING_SEAT_ACCEPTED, and BOOKING_PAID (when the
            payment accepted the booking) payloads. Every version's
            builder-produced payload carries a `payload.platformOAuthClientId`
            field naming the owning platform OAuth client (`null` for
            non-platform events; for the flat-delivered
            MEETING_STARTED/MEETING_ENDED bodies the field appears at the top
            level of the body). Zapier deliveries, custom payload templates that
            do not reference the field, the `AFTER_HOSTS_CAL_VIDEO_NO_SHOW` /
            `AFTER_GUESTS_CAL_VIDEO_NO_SHOW` bodies (delivered verbatim from the
            fire-time blob, never built) and the legacy
            `FORM_SUBMITTED_NO_EVENT` fallback delivery omit it.
          example: '2021-10-20'
        oAuthClientId:
          type: string
        id:
          type: number
        subscriberUrl:
          type: string
        active:
          type: boolean
        secret:
          type: string
      required:
        - payloadTemplate
        - triggers
        - version
        - oAuthClientId
        - id
        - subscriberUrl
        - active
    WebhookCustomHeaderOutputDto:
      type: object
      properties:
        name:
          type: string
          example: Authorization
        value:
          type: string
          description: Always redacted; stored header values are never returned.
          example: '***'
      required:
        - name
        - value

````
