---
title: Get team default conferencing application
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/get-team-default-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.820324Z'
content_hash: 78ef2b11bf69babd65c9b9dc9169a349d11a97e93d22a9c6a03a3168fee1da5a
breadcrumbs: []
parent: null
order: 302
license: null
---

# Get team default conferencing application

> Required membership role: `team admin`. PBAC permission: `team.readConferencing`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/conferencing/default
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
  /v2/organizations/{orgId}/teams/{teamId}/conferencing/default:
    get:
      tags:
        - Orgs / Teams / Conferencing
      summary: Get team default conferencing application
      description: >-
        Required membership role: `team admin`. PBAC permission:
        `team.readConferencing`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_APPS_READ` scope is required.
      operationId: OrganizationsConferencingController_getTeamDefaultApp
      parameters:
        - name: orgId
          required: true
          in: path
          schema:
            type: number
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
                $ref: >-
                  #/components/schemas/GetDefaultConferencingAppOutputResponseDto
components:
  schemas:
    GetDefaultConferencingAppOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/DefaultConferencingAppsOutputDto'
      required:
        - status
    DefaultConferencingAppsOutputDto:
      type: object
      properties:
        appSlug:
          type: string
        appLink:
          type: string

````
