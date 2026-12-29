---
title: List organization conferencing applications
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/list-organization-conferencing-applications
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.820852Z'
content_hash: 02708ee41535d36c0b9087982bbed78e4fbc50aabf8a7c8aff91d4a347f0ecb9
breadcrumbs: []
parent: null
order: 303
license: null
---

# List organization conferencing applications

> Lists the conferencing apps installed on the organization itself, not those installed on its teams or members. Required membership role: `org admin`. PBAC permission: `team.readConferencing`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/conferencing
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
  /v2/organizations/{orgId}/conferencing:
    get:
      tags:
        - Orgs / Teams / Conferencing
      summary: List organization conferencing applications
      description: >-
        Lists the conferencing apps installed on the organization itself, not
        those installed on its teams or members. Required membership role: `org
        admin`. PBAC permission: `team.readConferencing`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.
        If accessed using an OAuth access token, the `TEAM_APPS_READ` scope is
        required.
      operationId: OrganizationsConferencingController_listOrgConferencingApps
      parameters:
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
                $ref: '#/components/schemas/ConferencingAppsOutputResponseDto'
components:
  schemas:
    ConferencingAppsOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
        data:
          type: array
          items:
            $ref: '#/components/schemas/ConferencingAppsOutputDto'
      required:
        - status
        - data
    ConferencingAppsOutputDto:
      type: object
      properties:
        id:
          type: number
          description: Id of the conferencing app credentials
        type:
          type: string
          example: google_video
          description: Type of conferencing app
        userId:
          type: number
          description: Id of the user associated to the conferencing app
        invalid:
          type: boolean
          nullable: true
          example: true
          description: Whether if the connection is working or not.
      required:
        - id
        - type
        - userId

````
