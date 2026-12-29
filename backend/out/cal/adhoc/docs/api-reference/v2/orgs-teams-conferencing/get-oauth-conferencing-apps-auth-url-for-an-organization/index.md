---
title: Get OAuth conferencing app's auth URL for an organization
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/get-oauth-conferencing-apps-auth-url-for-an-organization
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.819835Z'
content_hash: b88b9d99604e7510ed81a8e18d4e2766fbe75fc304a212fd523b6ee2893992a2
breadcrumbs: []
parent: null
order: 301
license: null
---

# Get OAuth conferencing app's auth URL for an organization

> Returns the URL to send an organization admin to so they can authorize Zoom or Microsoft Teams once for the whole organization. The resulting credential is owned by the organization, so every team and member below it can use the app without its own OAuth handshake. Redirect their browser to it - the provider then returns them to a callback already registered by Cal.com. `returnTo` and `onErrorReturnTo` must each be a relative path or an absolute http(s) URL. The returned URL expires 10 minutes after this call, so redirect immediately rather than caching it. Walkthrough: https://cal.com/docs/api-reference/v2/conferencing-apps. Required membership role: `org admin`. PBAC permission: `team.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/conferencing/{app}/oauth/auth-url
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
  /v2/organizations/{orgId}/conferencing/{app}/oauth/auth-url:
    get:
      tags:
        - Orgs / Teams / Conferencing
      summary: Get OAuth conferencing app's auth URL for an organization
      description: >-
        Returns the URL to send an organization admin to so they can authorize
        Zoom or Microsoft Teams once for the whole organization. The resulting
        credential is owned by the organization, so every team and member below
        it can use the app without its own OAuth handshake. Redirect their
        browser to it - the provider then returns them to a callback already
        registered by Cal.com. `returnTo` and `onErrorReturnTo` must each be a
        relative path or an absolute http(s) URL. The returned URL expires 10
        minutes after this call, so redirect immediately rather than caching it.
        Walkthrough: https://cal.com/docs/api-reference/v2/conferencing-apps.
        Required membership role: `org admin`. PBAC permission: `team.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_APPS_WRITE` scope is required.
      operationId: OrganizationsConferencingController_getOrgOAuthUrl
      parameters:
        - name: Authorization
          required: true
          in: header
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
        - name: returnTo
          required: true
          in: query
          schema:
            type: string
        - name: onErrorReturnTo
          required: true
          in: query
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetConferencingAppsOauthUrlResponseDto'
components:
  schemas:
    GetConferencingAppsOauthUrlResponseDto:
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
