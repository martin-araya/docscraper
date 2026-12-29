---
title: List permissions for an organization team role
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-roles-permissions/list-permissions-for-an-organization-team-role
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.838798Z'
content_hash: 23c7509cc7ab6e7fc1506c05ee1b40f97744c4aea0e0193c47ae9784ed10cd2f
breadcrumbs: []
parent: null
order: 324
license: null
---

# List permissions for an organization team role

> Required membership role: `org admin`. PBAC permission: `role.readTeamRoles`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/roles/{roleId}/permissions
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
    get:
      tags:
        - Orgs / Teams / Roles / Permissions
      summary: List permissions for an organization team role
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `role.readTeamRoles`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsTeamsRolesPermissionsController_listPermissions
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
                $ref: '#/components/schemas/GetTeamRolePermissionsOutput'
components:
  schemas:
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
