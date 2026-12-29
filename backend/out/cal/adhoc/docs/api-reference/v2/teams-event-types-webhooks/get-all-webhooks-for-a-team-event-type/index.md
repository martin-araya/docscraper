---
title: Get all webhooks for a team event type
source_url: https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/get-all-webhooks-for-a-team-event-type
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.921965Z'
content_hash: bf323cbdabff3b7acfbc300aaed84d2d4f82246ae064a9373e8652b88db3a495
breadcrumbs: []
parent: null
order: 438
license: null
---

# Get all webhooks for a team event type

> If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/teams/{teamId}/event-types/{eventTypeId}/webhooks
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
  /v2/teams/{teamId}/event-types/{eventTypeId}/webhooks:
    get:
      tags:
        - Teams / Event Types / Webhooks
      summary: Get all webhooks for a team event type
      description: >-
        If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_READ`
        scope is required.
      operationId: TeamsEventTypesWebhooksController_getTeamEventTypeWebhooks
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: eventTypeId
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventTypeWebhooksOutputResponseDto'
components:
  schemas:
    EventTypeWebhooksOutputResponseDto:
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
            $ref: '#/components/schemas/EventTypeWebhookOutputDto'
      required:
        - status
        - data
    EventTypeWebhookOutputDto:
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
        eventTypeId:
          type: number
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
        - eventTypeId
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
