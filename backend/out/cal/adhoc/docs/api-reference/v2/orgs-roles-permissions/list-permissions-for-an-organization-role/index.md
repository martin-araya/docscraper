---
title: List permissions for an organization role
source_url: https://cal.com/docs/api-reference/v2/orgs-roles-permissions/list-permissions-for-an-organization-role
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.799528Z'
content_hash: a254c02f90ceed8d9646f070a57d113161437c32758e0b37210fba8693d482c0
breadcrumbs: []
parent: null
order: 276
license: null
---

# List permissions for an organization role

> Required membership role: `org admin`. PBAC permission: `role.readOrgRoles`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/roles/{roleId}/permissions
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
    get:
      tags:
        - Orgs / Roles / Permissions
      summary: List permissions for an organization role
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `role.readOrgRoles`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsRolesPermissionsController_listPermissions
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetOrgRolePermissionsOutput'
components:
  schemas:
    GetOrgRolePermissionsOutput:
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
