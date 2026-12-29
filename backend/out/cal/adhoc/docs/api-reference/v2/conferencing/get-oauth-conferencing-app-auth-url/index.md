---
title: Get OAuth conferencing app auth URL
source_url: https://cal.com/docs/api-reference/v2/conferencing/get-oauth-conferencing-app-auth-url
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.637468Z'
content_hash: 8464ab65fee479907f1a5c9132fa9c95d374ba9ff57369d59fe130d0d8648fab
breadcrumbs: []
parent: null
order: 58
license: null
---

# Get OAuth conferencing app auth URL

> Returns the URL to send the user to so they can authorize Zoom or Microsoft Teams. Redirect the user's browser to it - the provider then returns them to a callback already registered by Cal.com, which stores the credential against the owner of the access token that started the flow. `returnTo` and `onErrorReturnTo` must each be a relative path or an absolute http(s) URL. The returned URL expires 10 minutes after this call, so redirect immediately rather than caching it. Walkthrough: https://cal.com/docs/api-reference/v2/conferencing-apps. If accessed using an OAuth access token, the `APPS_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/conferencing/{app}/oauth/auth-url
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
  /v2/conferencing/{app}/oauth/auth-url:
    get:
      tags:
        - Conferencing
      summary: Get OAuth conferencing app auth URL
      description: >-
        Returns the URL to send the user to so they can authorize Zoom or
        Microsoft Teams. Redirect the user's browser to it - the provider then
        returns them to a callback already registered by Cal.com, which stores
        the credential against the owner of the access token that started the
        flow. `returnTo` and `onErrorReturnTo` must each be a relative path or
        an absolute http(s) URL. The returned URL expires 10 minutes after this
        call, so redirect immediately rather than caching it. Walkthrough:
        https://cal.com/docs/api-reference/v2/conferencing-apps. If accessed
        using an OAuth access token, the `APPS_WRITE` scope is required.
      operationId: ConferencingController_redirect
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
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
