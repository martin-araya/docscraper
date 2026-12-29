---
title: Get event-type calendar-invite templates
source_url: https://cal.com/docs/api-reference/v2/event-types/get-event-type-calendar-invite-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.683727Z'
content_hash: 9dd5e74afbeb8a7561604d464f29940f87a8f2224932811b216602b0f66a9f17
breadcrumbs: []
parent: null
order: 121
license: null
---

# Get event-type calendar-invite templates

> Returns host and guest invite-description settings resolved from the event type, organization default when the mode is `inherit`, then Cal.com's standard description. Access matches reading the event type; OAuth clients require `EVENT_TYPE_READ`. Custom templates are limited to 5,000 characters. Managed children inherit their parent's templates and are marked read-only. Host templates are private and are not included in event-type responses.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/event-types/{eventTypeId}/calendar-invites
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
    get:
      tags:
        - Event Types
      summary: Get event-type calendar-invite templates
      description: >-
        Returns host and guest invite-description settings resolved from the
        event type, organization default when the mode is `inherit`, then
        Cal.com's standard description. Access matches reading the event type;
        OAuth clients require `EVENT_TYPE_READ`. Custom templates are limited to
        5,000 characters. Managed children inherit their parent's templates and
        are marked read-only. Host templates are private and are not included in
        event-type responses.
      operationId: EventTypesController_2026_06_12_getEventTypeCalendarInvites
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventTypeCalendarInvitesOutput'
components:
  schemas:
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
