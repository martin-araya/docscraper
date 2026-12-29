---
title: Remove a permission from an organization team role
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-roles-permissions/remove-a-permission-from-an-organization-team-role
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.839389Z'
content_hash: b96c19665d38dd7cc085f4bd207baf4660e9dc541efa442128ca29dc222a7329
breadcrumbs: []
parent: null
order: 325
license: null
---

# Remove a permission from an organization team role



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}/permissions/{permission}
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
  /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}/permissions/{permission}:
    delete:
      tags:
        - Orgs / Teams / Roles / Permissions
      summary: Remove a permission from an organization team role
      operationId: OrganizationsTeamsRolesPermissionsController_removePermission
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
        - name: permission
          required: true
          in: path
          schema:
            type: string
      responses:
        '204':
          description: ''

````
