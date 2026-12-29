---
title: Get team event-type calendar-invite templates
source_url: https://cal.com/docs/api-reference/v2/team-event-types/get-team-event-type-calendar-invite-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.903645Z'
content_hash: 508e358023adc46f9def1f4b7990f43c2c6c18219a38d9ac1b762ccd6c51dc7c
breadcrumbs: []
parent: null
order: 419
license: null
---

# Get team event-type calendar-invite templates

> Returns host and guest settings resolved from the event type, an organization default when available, then Cal.com's standard description. Access matches reading the team event type: the `eventType.readTeamEventTypes` PBAC permission, or team ADMIN/OWNER role when PBAC does not grant it. OAuth clients require `TEAM_EVENT_TYPE_READ`. Custom templates are limited to 5,000 characters. Event types outside the requested team return 404. Managed children inherit their parent's settings and are marked read-only.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/teams/{teamId}/event-types/{eventTypeId}/calendar-invites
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
  /v2/teams/{teamId}/event-types/{eventTypeId}/calendar-invites:
    get:
      tags:
        - Team Event Types
      summary: Get team event-type calendar-invite templates
      description: >-
        Returns host and guest settings resolved from the event type, an
        organization default when available, then Cal.com's standard
        description. Access matches reading the team event type: the
        `eventType.readTeamEventTypes` PBAC permission, or team ADMIN/OWNER role
        when PBAC does not grant it. OAuth clients require
        `TEAM_EVENT_TYPE_READ`. Custom templates are limited to 5,000
        characters. Event types outside the requested team return 404. Managed
        children inherit their parent's settings and are marked read-only.
      operationId: TeamsEventTypesController_2026_06_12_getTeamEventTypeCalendarInvites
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
          description: >-
            Numeric event type ID or its UUID. Accepts the canonical UUID or its
            short-uuid (Flickr Base58) form, e.g. the one in an
            app.cal.com/links/{uuid} URL.
          schema:
            oneOf:
              - title: Numeric ID
                type: number
              - title: UUID or short UUID
                type: string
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
