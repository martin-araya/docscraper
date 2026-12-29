---
title: Update organization calendar-invite defaults
source_url: https://cal.com/docs/api-reference/v2/orgs-calendar-invites/update-organization-calendar-invite-defaults
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.787558Z'
content_hash: cf1ca34f2ba359223b0c350ae6d8a110ba14b97b7845c19f06f80b5f0e069175
breadcrumbs: []
parent: null
order: 259
license: null
---

# Update organization calendar-invite defaults

> Updates one or both host and guest organization defaults; omitted audiences are unchanged. Access matches the web organization procedure: the `organization.update` PBAC permission grants access, or the ORG_ADMIN role applies when PBAC is not granting it. OAuth clients require `ORG_PROFILE_WRITE`. Platform organizations must have the Essentials plan; regular organizations are not subject to platform plan gating. `custom` templates are limited to 5,000 characters and sanitized before saving; Markdown links are preserved. An `inherit` mode clears the organization default. Event types resolve their own custom template first, then this default, then Cal.com's standard description.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/calendar-invites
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
  /v2/organizations/{orgId}/calendar-invites:
    patch:
      tags:
        - Orgs / Calendar Invites
      summary: Update organization calendar-invite defaults
      description: >-
        Updates one or both host and guest organization defaults; omitted
        audiences are unchanged. Access matches the web organization procedure:
        the `organization.update` PBAC permission grants access, or the
        ORG_ADMIN role applies when PBAC is not granting it. OAuth clients
        require `ORG_PROFILE_WRITE`. Platform organizations must have the
        Essentials plan; regular organizations are not subject to platform plan
        gating. `custom` templates are limited to 5,000 characters and sanitized
        before saving; Markdown links are preserved. An `inherit` mode clears
        the organization default. Event types resolve their own custom template
        first, then this default, then Cal.com's standard description.
      operationId: OrganizationsCalendarInvitesController_updateOrganizationCalendarInvites
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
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
              $ref: '#/components/schemas/OrganizationCalendarInvitesInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrganizationCalendarInvitesOutput'
components:
  schemas:
    OrganizationCalendarInvitesInput:
      type: object
      properties:
        host:
          description: Organization default for host calendar-invite descriptions.
          example:
            mode: custom
            template: Meeting with {ATTENDEE}
          allOf:
            - $ref: '#/components/schemas/OrganizationCalendarInviteTemplateInputDto'
        guest:
          description: Organization default for guest calendar-invite descriptions.
          example:
            mode: inherit
          allOf:
            - $ref: '#/components/schemas/OrganizationCalendarInviteTemplateInputDto'
    OrganizationCalendarInvitesOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          $ref: '#/components/schemas/OrganizationCalendarInvitesDataOutput'
      required:
        - status
        - data
    OrganizationCalendarInviteTemplateInputDto:
      type: object
      properties:
        mode:
          type: string
          description: >-
            Use the Cal.com standard description with `inherit`, or set an
            organization default with `custom`.
          enum:
            - inherit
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
    OrganizationCalendarInvitesDataOutput:
      type: object
      properties:
        host:
          $ref: '#/components/schemas/OrganizationCalendarInviteTemplateOutput'
        guest:
          $ref: '#/components/schemas/OrganizationCalendarInviteTemplateOutput'
      required:
        - host
        - guest
    OrganizationCalendarInviteTemplateOutput:
      type: object
      properties:
        mode:
          type: string
          description: >-
            Whether the organization uses the standard description or its custom
            default.
          enum:
            - inherit
            - custom
          example: custom
        template:
          type: string
          nullable: true
          description: >-
            The organization default template, or null when the standard
            description is used.
          example: 'Organization default: {LINK_TITLE}'
      required:
        - mode
        - template

````
