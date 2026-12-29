---
title: Get organization calendar-invite defaults
source_url: https://cal.com/docs/api-reference/v2/orgs-calendar-invites/get-organization-calendar-invite-defaults
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.786804Z'
content_hash: bf5c608ff11bdfd0309692c9939fe96b4a5322236e221fa0b77cae1c24a5032e
breadcrumbs: []
parent: null
order: 258
license: null
---

# Get organization calendar-invite defaults

> Returns the host and guest organization defaults used when an event type inherits its calendar-invite description. Access matches the web organization procedure: the `organization.update` PBAC permission grants access, or the ORG_ADMIN role applies when PBAC is not granting it. OAuth clients require `ORG_PROFILE_READ`. Custom templates are limited to 5,000 characters. Platform organizations must have the Essentials plan; regular organizations are not subject to platform plan gating. An `inherit` mode uses Cal.com's standard invite description.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/calendar-invites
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
    get:
      tags:
        - Orgs / Calendar Invites
      summary: Get organization calendar-invite defaults
      description: >-
        Returns the host and guest organization defaults used when an event type
        inherits its calendar-invite description. Access matches the web
        organization procedure: the `organization.update` PBAC permission grants
        access, or the ORG_ADMIN role applies when PBAC is not granting it.
        OAuth clients require `ORG_PROFILE_READ`. Custom templates are limited
        to 5,000 characters. Platform organizations must have the Essentials
        plan; regular organizations are not subject to platform plan gating. An
        `inherit` mode uses Cal.com's standard invite description.
      operationId: OrganizationsCalendarInvitesController_getOrganizationCalendarInvites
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrganizationCalendarInvitesOutput'
components:
  schemas:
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
