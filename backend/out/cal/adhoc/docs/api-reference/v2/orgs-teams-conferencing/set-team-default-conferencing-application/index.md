---
title: Set team default conferencing application
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/set-team-default-conferencing-application
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.823645Z'
content_hash: 2f6725f6bfcfd31152c83c3991bdcb28d89756bd3f8ffdb56011c5945ceec102
breadcrumbs: []
parent: null
order: 307
license: null
---

# Set team default conferencing application

> Required membership role: `team admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/teams/{teamId}/conferencing/{app}/default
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
  /v2/organizations/{orgId}/teams/{teamId}/conferencing/{app}/default:
    post:
      tags:
        - Orgs / Teams / Conferencing
      summary: Set team default conferencing application
      description: >-
        Required membership role: `team admin`. PBAC permission: `team.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_APPS_WRITE` scope is required.
      operationId: OrganizationsConferencingController_setTeamDefaultApp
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
              - google-meet
              - zoom
              - msteams
              - daily-video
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
                $ref: >-
                  #/components/schemas/SetDefaultConferencingAppOutputResponseDto
components:
  schemas:
    SetDefaultConferencingAppOutputResponseDto:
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
