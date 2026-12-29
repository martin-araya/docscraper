---
title: Update event-type calendar-invite templates
source_url: https://cal.com/docs/api-reference/v2/event-types/update-event-type-calendar-invite-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.691836Z'
content_hash: c3ab7e944ee1c942b8babb4db0872dea2c1f1cc2fb8ed8abea93c28fc85c59fb
breadcrumbs: []
parent: null
order: 129
license: null
---

# Update event-type calendar-invite templates

> Updates host and/or guest settings without changing other event-type fields; omitted audiences remain unchanged. `inherit` uses the organization default, `standard` uses Cal.com's standard description, and `custom` uses a supplied template of at most 5,000 characters. HTML tags are stripped and Markdown links are kept. Managed children are read-only and return HTTP 400; update their parent. Access matches updating the event type; OAuth clients require `EVENT_TYPE_WRITE`.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/event-types/{eventTypeId}/calendar-invites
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
  /v2/event-types/{eventTypeId}/calendar-invites:
    patch:
      tags:
        - Event Types
      summary: Update event-type calendar-invite templates
      description: >-
        Updates host and/or guest settings without changing other event-type
        fields; omitted audiences remain unchanged. `inherit` uses the
        organization default, `standard` uses Cal.com's standard description,
        and `custom` uses a supplied template of at most 5,000 characters. HTML
        tags are stripped and Markdown links are kept. Managed children are
        read-only and return HTTP 400; update their parent. Access matches
        updating the event type; OAuth clients require `EVENT_TYPE_WRITE`.
      operationId: EventTypesController_2026_06_12_updateEventTypeCalendarInvites
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2026-06-12. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2026-06-12'
            default: '2026-06-12'
        - name: eventTypeId
          required: true
          in: path
          schema:
            type: number
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CalendarInvitesInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventTypeCalendarInvitesOutput'
components:
  schemas:
    CalendarInvitesInput:
      type: object
      properties:
        host:
          description: Host calendar-invite description settings.
          example:
            mode: custom
            template: Meeting with {ATTENDEE}
          allOf:
            - $ref: '#/components/schemas/CalendarInviteTemplateInputDto'
        guest:
          description: Guest calendar-invite description settings.
          example:
            mode: inherit
          allOf:
            - $ref: '#/components/schemas/CalendarInviteTemplateInputDto'
    EventTypeCalendarInvitesOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          $ref: '#/components/schemas/EventTypeCalendarInvitesDataOutput'
      required:
        - status
        - data
    CalendarInviteTemplateInputDto:
      type: object
      properties:
        mode:
          type: string
          description: >-
            Template source. `inherit` uses the organization default, `standard`
            uses Cal.com's standard description, and `custom` uses this object's
            template.
          enum:
            - inherit
            - standard
            - custom
          example: custom
        template:
          type: string
          description: >-
            Custom Markdown description. Required only when mode is custom;
            maximum length is 5000 characters.
          example: Meeting with {ATTENDEE} about {LINK_TITLE}
      required:
        - mode
    EventTypeCalendarInvitesDataOutput:
      type: object
      properties:
        host:
          $ref: '#/components/schemas/EventTypeCalendarInviteTemplateOutput'
        guest:
          $ref: '#/components/schemas/EventTypeCalendarInviteTemplateOutput'
        readOnly:
          type: boolean
          description: >-
            Whether this event type is a managed child and its templates are
            read-only.
          example: false
        hasOrganization:
          type: boolean
          description: Whether this event type resolves through an organization.
          example: true
      required:
        - host
        - guest
        - readOnly
        - hasOrganization
    EventTypeCalendarInviteTemplateOutput:
      type: object
      properties:
        mode:
          type: string
          description: The effective source selected for this event type.
          enum:
            - inherit
            - standard
            - custom
          example: custom
        template:
          type: string
          nullable: true
          description: >-
            The event type's custom template, or null when it inherits or uses
            the standard description.
          example: Meeting with {ATTENDEE}
        organizationTemplate:
          type: string
          nullable: true
          description: >-
            The organization default template, or null when no organization
            default is configured.
          example: 'Organization default: {LINK_TITLE}'
      required:
        - mode
        - template
        - organizationTemplate

````
