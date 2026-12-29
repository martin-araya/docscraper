---
title: List a webhook’s deliveries
source_url: https://cal.com/docs/api-reference/v2/webhooks/list-a-webhook%E2%80%99s-deliveries
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.951684Z'
content_hash: 123c9152791c2132369a333612a69337ae5bcaad8dffbed85880ea521ed6b0bb
breadcrumbs: []
parent: null
order: 483
license: null
---

# List a webhook’s deliveries

> Returns delivery summaries in a range of at most 30 calendar days, newest first. Invisible or missing webhooks return an empty list. Team access still requires webhook.read and booking.read. If accessed using a third-party OAuth access token, the token must include `BOOKING_READ` and the scope matching the webhook's owner (`WEBHOOK_READ` for personal webhooks, `EVENT_TYPE_READ` for personal event-type webhooks, `TEAM_EVENT_TYPE_READ` for team event-type webhooks, `ORG_EVENT_TYPE_READ` for organization event-type webhooks, and `ORG_WEBHOOK_READ` for organization or team webhooks).



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/webhooks/{webhookId}/deliveries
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
  /v2/webhooks/{webhookId}/deliveries:
    get:
      tags:
        - Webhooks
      summary: List a webhook’s deliveries
      description: >-
        Returns delivery summaries in a range of at most 30 calendar days,
        newest first. Invisible or missing webhooks return an empty list. Team
        access still requires webhook.read and booking.read. If accessed using a
        third-party OAuth access token, the token must include `BOOKING_READ`
        and the scope matching the webhook's owner (`WEBHOOK_READ` for personal
        webhooks, `EVENT_TYPE_READ` for personal event-type webhooks,
        `TEAM_EVENT_TYPE_READ` for team event-type webhooks,
        `ORG_EVENT_TYPE_READ` for organization event-type webhooks, and
        `ORG_WEBHOOK_READ` for organization or team webhooks).
      operationId: WebhooksController_getWebhookDeliveries
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: webhookId
          required: true
          in: path
          schema:
            type: string
        - name: from
          required: true
          in: query
          description: Inclusive ISO 8601 date-time range start
          schema:
            type: string
        - name: to
          required: true
          in: query
          description: >-
            Exclusive ISO 8601 date-time range end; at most 30 calendar days
            after from
          schema:
            type: string
        - name: timeZone
          required: false
          in: query
          schema:
            default: UTC
            type: string
        - name: limit
          required: false
          in: query
          schema:
            minimum: 1
            maximum: 100
            default: 25
            type: number
        - name: cursorAt
          required: false
          in: query
          description: Creation time from nextCursor.at; requires cursorId
          schema:
            type: string
        - name: cursorId
          required: false
          in: query
          description: Delivery ID from nextCursor.id; requires cursorAt
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/WebhookDeliveriesOutput'
components:
  schemas:
    WebhookDeliveriesOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
        data:
          type: array
          items:
            $ref: '#/components/schemas/WebhookDeliveryOutput'
        nextCursor:
          nullable: true
          type: object
          allOf:
            - $ref: '#/components/schemas/WebhookDeliveryCursorOutput'
      required:
        - status
        - data
        - nextCursor
    WebhookDeliveryOutput:
      type: object
      properties:
        id:
          type: string
        webhookId:
          type: string
        triggerEvent:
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
            - WORKFLOW_REMINDER
            - CAL_EVENT_REGISTRATION_REQUESTED
            - CAL_EVENT_REGISTRATION_CONFIRMED
            - CAL_EVENT_REGISTRATION_WAITLISTED
            - CAL_EVENT_REGISTRATION_DECLINED
            - CAL_EVENT_REGISTRATION_CANCELLED
            - SEQUENCE_BOOKING_CREATED
          type: string
        bookingUid:
          type: string
          nullable: true
        status:
          enum:
            - RETRYING
            - DELIVERED
            - FAILED
          type: string
        attemptCount:
          type: number
        lastStatusCode:
          type: number
          nullable: true
        lastErrorKind:
          nullable: true
          enum:
            - TIMEOUT
            - NETWORK
            - BLOCKED_URL
          type: string
        createdAt:
          format: date-time
          type: string
        lastAttemptAt:
          format: date-time
          type: string
      required:
        - id
        - webhookId
        - triggerEvent
        - bookingUid
        - status
        - attemptCount
        - lastStatusCode
        - lastErrorKind
        - createdAt
        - lastAttemptAt
    WebhookDeliveryCursorOutput:
      type: object
      properties:
        at:
          format: date-time
          type: string
        id:
          type: string
      required:
        - at
        - id

````
