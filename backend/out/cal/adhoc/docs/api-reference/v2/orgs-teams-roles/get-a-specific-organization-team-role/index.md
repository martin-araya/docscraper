---
title: Get a specific organization team role
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-roles/get-a-specific-organization-team-role
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.843639Z'
content_hash: d4472dd7bb2d875b459ecadc11dca362aedf08ef704f1c48f8be5cfaca2cc257
breadcrumbs: []
parent: null
order: 330
license: null
---

# Get a specific organization team role

> Required membership role: `org admin`. PBAC permission: `role.readTeamRoles`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}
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
  /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}:
    get:
      tags:
        - Orgs / Teams / Roles
      summary: Get a specific organization team role
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `role.readTeamRoles`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsTeamsRolesController_getRole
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetTeamRoleOutput'
components:
  schemas:
    GetTeamRoleOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/TeamRoleOutput'
      required:
        - status
        - data
    TeamRoleOutput:
      type: object
      properties:
        id:
          type: string
          description: Unique identifier for the role
        name:
          type: string
          description: Name of the role
        color:
          type: string
          nullable: true
          description: Color for the role (hex code)
        description:
          type: string
          nullable: true
          description: Description of the role
        teamId:
          type: number
          nullable: true
          description: Team ID this role belongs to
        type:
          enum:
            - SYSTEM
            - CUSTOM
          type: string
          description: Type of role
        permissions:
          type: array
          description: Permissions assigned to this role in 'resource.action' format.
          example:
            - booking.read
            - eventType.create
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
        createdAt:
          type: string
          description: When the role was created
        updatedAt:
          type: string
          description: When the role was last updated
      required:
        - id
        - name
        - type
        - permissions
        - createdAt
        - updatedAt

````
