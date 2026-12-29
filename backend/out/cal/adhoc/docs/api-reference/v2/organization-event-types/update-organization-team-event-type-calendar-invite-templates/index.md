---
title: Update organization team event-type calendar-invite templates
source_url: https://cal.com/docs/api-reference/v2/organization-event-types/update-organization-team-event-type-calendar-invite-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.765647Z'
content_hash: c6afd448eced7145ce834ed3d428b2be321c7f8b9c40701795e6bab3ec02c3ca
breadcrumbs: []
parent: null
order: 226
license: null
---

# Update organization team event-type calendar-invite templates

> Updates one or both audiences without changing other event-type fields; omitted audiences remain unchanged. Access matches updating the team event type: the `eventType.update` PBAC permission, or team ADMIN/OWNER role when PBAC does not grant it. OAuth clients require `TEAM_EVENT_TYPE_WRITE`. Custom templates are limited to 5,000 characters; HTML tags are stripped and Markdown links are kept. Managed children are read-only and return HTTP 400. A team-scope mismatch returns 404.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/calendar-invites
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
  /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/calendar-invites:
    patch:
      tags:
        - Organization Event Types
      summary: Update organization team event-type calendar-invite templates
      description: >-
        Updates one or both audiences without changing other event-type fields;
        omitted audiences remain unchanged. Access matches updating the team
        event type: the `eventType.update` PBAC permission, or team ADMIN/OWNER
        role when PBAC does not grant it. OAuth clients require
        `TEAM_EVENT_TYPE_WRITE`. Custom templates are limited to 5,000
        characters; HTML tags are stripped and Markdown links are kept. Managed
        children are read-only and return HTTP 400. A team-scope mismatch
        returns 404.
      operationId: >-
        OrganizationsEventTypesController_2026_06_12_updateTeamEventTypeCalendarInvites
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
        - name: x-cal-secret-key
          in: header
          description: For platform customers - OAuth client secret key
          required: false
          schema:
            type: string
        - name: x-cal-client-id
          in: header
          description: For platform customers - OAuth client ID
          required: false
          schema:
            type: string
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
        - name: orgId
          required: true
          in: path
          schema:
            type: number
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
