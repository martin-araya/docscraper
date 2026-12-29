---
title: Save organization conferencing app OAuth credentials
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/save-organization-conferencing-app-oauth-credentials
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.822795Z'
content_hash: 39d59d0e5e8b8bb0485706d84101caf1f1f9cefb7c32b5594dc49aecaca6d297
breadcrumbs: []
parent: null
order: 306
license: null
---

# Save organization conferencing app OAuth credentials

> Required membership role: `org admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/conferencing/{app}/oauth/callback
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
  /v2/organizations/{orgId}/conferencing/{app}/oauth/callback:
    get:
      tags:
        - Orgs / Teams / Conferencing
      summary: Save organization conferencing app OAuth credentials
      description: >-
        Required membership role: `org admin`. PBAC permission: `team.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_APPS_WRITE` scope is required.
      operationId: OrganizationsConferencingController_saveOrgOauthCredentials
      parameters:
        - name: state
          required: true
          in: query
          schema:
            type: string
        - name: code
          required: true
          in: query
          schema:
            type: string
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

````
