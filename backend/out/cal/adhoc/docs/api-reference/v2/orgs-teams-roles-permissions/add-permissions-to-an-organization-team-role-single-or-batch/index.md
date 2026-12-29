---
title: Add permissions to an organization team role (single or batch)
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-roles-permissions/add-permissions-to-an-organization-team-role-single-or-batch
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.838088Z'
content_hash: c0a484eb9dd20f23eafd7bf4cd686eae638b3770abde089bda6e7c246d4de21b
breadcrumbs: []
parent: null
order: 323
license: null
---

# Add permissions to an organization team role (single or batch)



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}/permissions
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
  /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}/permissions:
    post:
      tags:
        - Orgs / Teams / Roles / Permissions
      summary: Add permissions to an organization team role (single or batch)
      operationId: OrganizationsTeamsRolesPermissionsController_addPermissions
      parameters:
        - name: Authorization
          in: header
          description: >-
            For non-platform customers - value must be `Bearer <token>` where
            `<token>` is api key prefixed with cal_
          required: false
          schema:
            type: string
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
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: roleId
          required: true
          in: path
          schema:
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateTeamRolePermissionsInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetTeamRolePermissionsOutput'
components:
  schemas:
    CreateTeamRolePermissionsInput:
      type: object
      properties:
        permissions:
          type: array
          items:
            type: string
            enum:
              - role.create
              - role.read
              - role.readTeamRoles
              - role.update
              - role.delete
              - eventType.create
              - eventType.read
              - eventType.readTeamEventTypes
              - eventType.update
              - eventType.delete
              - calEvent.create
              - calEvent.read
              - calEvent.update
              - calEvent.delete
              - calEvent.readTeamAuditLogs
              - team.read
              - team.readTeamSettings
              - team.readConferencing
              - team.readVerifiedResources
              - team.readMemberships
              - team.update
              - team.delete
              - team.invite
              - team.remove
              - team.listMembers
              - team.listMembersPrivate
              - team.changeMemberRole
              - team.impersonate
              - team.readProfileSettings
              - team.readRoleSettings
              - team.readTagSettings
              - team.readBookingLimitPoolSettings
              - team.readGeneralSettings
              - team.readAppearanceSettings
              - booking.read
              - booking.readTeamBookings
              - booking.readTeamMemberBookings
              - booking.readRecordings
              - booking.update
              - booking.updateTeamBookings
              - booking.reassignTeamPastBookings
              - booking.readTeamAuditLogs
              - insights.read
              - insights.readBookings
              - insights.readRouting
              - insights.readOutOfOffice
              - insights.readRouterPosition
              - insights.readRoutingAvailability
              - insights.readCallHistory
              - insights.readWrongRouting
              - insights.receiveMonthlyDigest
              - workflow.create
              - workflow.read
              - workflow.readTeamWorkflows
              - workflow.update
              - workflow.delete
              - routingForm.create
              - routingForm.read
              - routingForm.readTeamRoutingForms
              - routingForm.update
              - routingForm.delete
              - routingForm.readTeamAuditLogs
              - routingForm.readResponsePii
              - webhook.create
              - webhook.read
              - webhook.update
              - webhook.delete
              - availability.readTeamAvailability
              - availability.updateTeamAvailability
              - featureOptIn.read
              - featureOptIn.update
              - app.read
              - discover.read
              - tag.create
              - tag.update
              - tag.delete
              - savedView.create
              - savedView.update
              - savedView.delete
          description: 'Permissions to add (format: resource.action)'
          example:
            - eventType.read
            - booking.read
      required:
        - permissions
    GetTeamRolePermissionsOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          type: array
          items:
            type: string
      required:
        - status
        - data

````
