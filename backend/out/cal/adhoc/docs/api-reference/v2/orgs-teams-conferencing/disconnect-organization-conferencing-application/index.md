---
title: Disconnect organization conferencing application
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/disconnect-organization-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.817724Z'
content_hash: 53011520918274fa7b8582cecb92cd9a9d4dcc14d48f99742cda51aef2e4a9bd
breadcrumbs: []
parent: null
order: 298
license: null
---

# Disconnect organization conferencing application

> Required membership role: `org admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/conferencing/{app}/disconnect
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
  /v2/organizations/{orgId}/conferencing/{app}/disconnect:
    delete:
      tags:
        - Orgs / Teams / Conferencing
      summary: Disconnect organization conferencing application
      description: >-
        Required membership role: `org admin`. PBAC permission: `team.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_APPS_WRITE` scope is required.
      operationId: OrganizationsConferencingController_disconnectOrgApp
      parameters:
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: app
          required: true
          in: path
          description: Conferencing application type
          schema:
            enum:
              - zoom
              - msteams
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: >-
                  #/components/schemas/DisconnectConferencingAppOutputResponseDto
components:
  schemas:
    DisconnectConferencingAppOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
      required:
        - status

````
