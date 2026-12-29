---
title: Get Event History
source_url: https://cal.com/docs/api-reference/v2/events/get-event-history
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.706362Z'
content_hash: 95c3f68af6a4cf2be121c0601f6d30f74476763be37e4fb43c233d4ad00aff34
breadcrumbs: []
parent: null
order: 150
license: null
---

# Get Event History

> Read an organization Cal Event’s audit History, newest first. Requires EVENT_READ for OAuth, the organization’s cal-event-history feature, accepted organization membership and owner access or the scoped calEvent.readTeamAuditLogs or calEvent.readOrgAuditLogs permission. General Event read access does not grant History access. Disabled History, missing events and denied access return 404. See https://cal.com/docs/api-reference/v2/access-control.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/events/{eventUuid}/history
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
  /v2/events/{eventUuid}/history:
    get:
      tags:
        - Events
      summary: Get Event History
      description: >-
        Read an organization Cal Event’s audit History, newest first. Requires
        EVENT_READ for OAuth, the organization’s cal-event-history feature,
        accepted organization membership and owner access or the scoped
        calEvent.readTeamAuditLogs or calEvent.readOrgAuditLogs permission.
        General Event read access does not grant History access. Disabled
        History, missing events and denied access return 404. See
        https://cal.com/docs/api-reference/v2/access-control.
      operationId: EventsController_getHistory
      parameters:
        - name: limit
          required: false
          in: query
          description: Number of entries, newest first. Defaults to 25.
          schema:
            minimum: 1
            maximum: 50
            example: 25
            type: number
        - name: cursor
          required: false
          in: query
          description: The previous page’s pagination.nextCursor.
          schema:
            format: uuid
            example: 019a0210-0000-7000-8000-000000000003
            type: string
        - name: eventUuid
          required: true
          in: path
          description: >-
            Event UUID. Accepts the canonical UUID (e.g.
            `018ff5cd-6dc4-7d57-bcbc-374702ca8b38`) or its short-uuid (Flickr
            Base58) form (e.g. `1cbZYoAFoJdwqN4tixezd5`).
          schema:
            type: string
        - name: cal-api-version
          in: header
          required: true
          schema:
            type: string
            example: '2026-09-22'
            default: '2026-09-22'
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
                $ref: '#/components/schemas/EventHistoryResponseDto'
        '400':
          description: Invalid UUID or pagination
        '401':
          description: Unauthenticated
        '404':
          description: Event not found or History unavailable
components:
  schemas:
    EventHistoryResponseDto:
      type: object
      properties:
        status:
          type: string
          description: The request’s success status.
          example: success
          enum:
            - success
        data:
          description: The event’s History.
          example:
            eventUuid: 019a0210-0000-7000-8000-000000000003
            entries: []
            referenceNames: {}
          allOf:
            - $ref: '#/components/schemas/EventHistoryDataDto'
        pagination:
          description: Cursor pagination metadata.
          example:
            nextCursor: null
            hasMore: false
          allOf:
            - $ref: '#/components/schemas/EventHistoryPaginationDto'
      required:
        - status
        - data
        - pagination
    EventHistoryDataDto:
      type: object
      properties:
        eventUuid:
          type: string
          description: The event’s canonical UUID.
          example: 019a0210-0000-7000-8000-000000000003
        entries:
          description: History entries, newest first.
          example: []
          type: array
          items:
            $ref: '#/components/schemas/EventHistoryEntryDto'
        referenceNames:
          type: object
          additionalProperties:
            type: string
          description: >-
            Resolved display names for the references on this page, keyed by
            host:<id>, coHost:<id>, tag:<id> or slackChannel:<id>. Missing keys
            represent unavailable references.
          example:
            host:7: Example host
            slackChannel:C1: events
      required:
        - eventUuid
        - entries
        - referenceNames
    EventHistoryPaginationDto:
      type: object
      properties:
        nextCursor:
          type: string
          description: The cursor for the next page, or null on the last page.
          example: null
          nullable: true
        hasMore:
          type: boolean
          description: Whether more entries exist.
          example: false
      required:
        - nextCursor
        - hasMore
    EventHistoryEntryDto:
      type: object
      properties:
        id:
          type: string
          description: The audit entry’s identifier.
          example: 019a0210-0000-7000-8000-000000000003
        action:
          type: string
          description: The recorded action.
          example: CAL_EVENT_MODIFIED
        timestamp:
          type: string
          description: When the action occurred, in ISO 8601 format.
          example: '2026-12-12T10:00:00Z'
        source:
          type: string
          description: The surface that performed the action.
          example: WEBAPP
        actor:
          description: The actor resolved at read time.
          example:
            type: USER
            displayName: Example host
          allOf:
            - $ref: '#/components/schemas/EventHistoryActorDto'
        session:
          description: >-
            Historical session times when recorded, otherwise current session
            times; null for entries without session context.
          nullable: true
          example:
            startTime: '2030-01-01T10:00:00Z'
            endTime: '2030-01-01T11:00:00Z'
            timeZone: UTC
          type: object
          allOf:
            - $ref: '#/components/schemas/EventHistorySessionDto'
        registration:
          description: Recorded registration context for registration entries.
          example:
            status: CONFIRMED
            previousStatus: null
            checkedIn: null
            noShow: null
            registrationAction: host_added
          allOf:
            - $ref: '#/components/schemas/EventHistoryRegistrationDto'
        guestDisplayName:
          type: string
          nullable: true
          description: >-
            The guest or attendee’s current display name, with email fallback;
            null when unavailable.
          example: Example guest
        timeZone:
          type: string
          description: >-
            The event’s IANA timezone, used as a fallback for dates without
            recorded timezone context.
          example: Europe/London
        changes:
          description: >-
            Recorded changes with typed JSON values and a kind discriminator.
            Internal record fields are excluded; absent values are null.
          example:
            - field: capacity
              label: Capacity
              kind: valueChange
              previous: 10
              next: 20
          type: array
          items:
            $ref: '#/components/schemas/EventHistoryChangeDto'
        unavailable:
          type: boolean
          description: Whether the stored entry cannot be interpreted.
          example: false
        truncated:
          type: boolean
          description: Whether the stored changes were truncated.
          example: false
      required:
        - id
        - action
        - timestamp
        - source
        - actor
        - session
        - changes
        - unavailable
        - truncated
    EventHistoryActorDto:
      type: object
      properties:
        type:
          type: string
          description: The kind of actor that performed the action.
          example: USER
        displayName:
          type: string
          description: The actor’s current display name, when available.
          example: Example host
          nullable: true
      required:
        - type
        - displayName
    EventHistorySessionDto:
      type: object
      properties:
        startTime:
          type: string
          description: The session’s start time in ISO 8601 format.
          example: '2030-01-01T10:00:00Z'
        endTime:
          type: string
          description: The session’s end time in ISO 8601 format.
          example: '2030-01-01T11:00:00Z'
        timeZone:
          type: string
          description: The session’s IANA timezone.
          example: Europe/London
      required:
        - startTime
        - endTime
        - timeZone
    EventHistoryRegistrationDto:
      type: object
      properties:
        status:
          type: string
          description: The recorded registration status.
          example: CONFIRMED
          nullable: true
        previousStatus:
          type: string
          description: The previous registration status.
          example: PENDING
          nullable: true
        checkedIn:
          type: boolean
          description: The recorded check-in state when changed, otherwise null.
          example: true
          nullable: true
        noShow:
          type: boolean
          description: The recorded no-show state when changed, otherwise null.
          example: false
          nullable: true
        registrationAction:
          type: string
          description: >-
            The host’s registration intent when state alone does not distinguish
            it.
          enum:
            - host_added
            - host_removed
          example: host_added
      required:
        - status
        - checkedIn
        - noShow
    EventHistoryChangeDto:
      type: object
      properties:
        field:
          type: string
          description: The changed field’s identifier.
          example: capacity
        label:
          type: string
          description: The changed field’s display label.
          example: Capacity
        kind:
          type: string
          description: >-
            Primitive changes use valueChange; changes involving arrays or
            objects use diff.
          enum:
            - valueChange
            - diff
          example: valueChange
        previous:
          oneOf:
            - type: string
              title: Absent value
              nullable: true
              enum:
                - null
            - type: string
              title: Text
            - type: number
              title: Number
            - type: boolean
              title: Boolean
            - type: array
              title: Array
              items: {}
            - type: object
              title: Object
              additionalProperties: true
          description: The typed previous JSON value, or null when absent.
          example: 10
        next:
          oneOf:
            - type: string
              title: Absent value
              nullable: true
              enum:
                - null
            - type: string
              title: Text
            - type: number
              title: Number
            - type: boolean
              title: Boolean
            - type: array
              title: Array
              items: {}
            - type: object
              title: Object
              additionalProperties: true
          description: The typed new JSON value, or null when absent.
          example: 20
      required:
        - field
        - label
        - kind
        - previous
        - next

````
