---
title: Remove multiple permissions from an organization role
source_url: https://cal.com/docs/api-reference/v2/orgs-roles-permissions/remove-multiple-permissions-from-an-organization-role
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.800698Z'
content_hash: 49c5b57d2072c3b1d3f0e9957f0e90b8648cb1d00bc37b9c5217d7322166092e
breadcrumbs: []
parent: null
order: 278
license: null
---

# Remove multiple permissions from an organization role

> Required membership role: `org admin`. PBAC permission: `role.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/roles/{roleId}/permissions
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
  /v2/organizations/{orgId}/roles/{roleId}/permissions:
    delete:
      tags:
        - Orgs / Roles / Permissions
      summary: Remove multiple permissions from an organization role
      description: >-
        Required membership role: `org admin`. PBAC permission: `role.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsRolesPermissionsController_removePermissions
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
        - name: permissions
          required: false
          in: query
          description: >-
            Permissions to remove (format: resource.action). Supports
            comma-separated values as well as repeated query params.
          schema:
            example: '?permissions=eventType.read,booking.read'
            type: array
            items:
              type: string
              enum:
                - '*.*'
                - role.create
                - role.read
                - role.readTeamRoles
                - role.readOrgRoles
                - role.update
                - role.delete
                - eventType.create
                - eventType.read
                - eventType.readTeamEventTypes
                - eventType.readOrgEventTypes
                - eventType.viewTeamEventTypes
                - eventType.update
                - eventType.delete
                - calEvent.create
                - calEvent.read
                - calEvent.update
                - calEvent.delete
                - calEvent.readOrgAuditLogs
                - team.create
                - team.read
                - team.readOrgTeams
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
                - organization.create
                - organization.read
                - organization.readMemberships
                - organization.readManagedOrganizations
                - organization.readDelegationCredentials
                - organization.listMembers
                - organization.listMembersPrivate
                - organization.readMemberAuditLogs
                - organization.invite
                - organization.remove
                - organization.manageBilling
                - organization.changeMemberRole
                - organization.impersonate
                - organization.passwordReset
                - organization.resetTwoFactor
                - organization.editUsers
                - organization.useApiKeys
                - organization.readImportSettings
                - organization.readImpersonationSettings
                - organization.readTwoFactorSettings
                - organization.readComplianceSettings
                - organization.readWebhookSettings
                - organization.readOAuthSettings
                - organization.readApiKeySettings
                - organization.readMcpSettings
                - organization.update
                - organization.delete
                - booking.read
                - booking.createVideoTokens
                - booking.readOrgBookings
                - booking.readRecordings
                - booking.update
                - booking.updateOrgBookings
                - booking.reassignOrgPastBookings
                - booking.readOrgAuditLogs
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
                - organization.attributes.read
                - organization.attributes.update
                - organization.attributes.delete
                - organization.attributes.create
                - organization.attributes.readSyncHistory
                - organization.attributes.editUsers
                - organization.attributes.readAuditLogs
                - routingForm.create
                - routingForm.read
                - routingForm.readTeamRoutingForms
                - routingForm.readOrgRoutingForms
                - routingForm.update
                - routingForm.delete
                - routingForm.readOrgAuditLogs
                - routingForm.readResponsePii
                - webhook.create
                - webhook.read
                - webhook.readOrgWebhooks
                - webhook.update
                - webhook.delete
                - availability.readTeamAvailability
                - availability.readOrgAvailability
                - availability.updateTeamAvailability
                - availability.updateOrgAvailability
                - availability.readOrgAuditLogs
                - ooo.readOrgOoo
                - watchlist.create
                - watchlist.read
                - watchlist.update
                - watchlist.delete
                - featureOptIn.read
                - featureOptIn.update
                - organization.customDomain.create
                - organization.customDomain.read
                - organization.customDomain.update
                - organization.customDomain.delete
                - app.read
                - app.addCalendar
                - app.addConferencing
                - discover.read
                - tag.create
                - tag.update
                - tag.delete
                - savedView.create
                - savedView.update
                - savedView.delete
                - oauthDelegation.create
                - oauthDelegation.read
                - oauthDelegation.delete
      responses:
        '204':
          description: ''

````
