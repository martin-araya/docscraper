---
title: Conferencing app OAuth callback
source_url: https://cal.com/docs/api-reference/v2/conferencing/conferencing-app-oauth-callback
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.636320Z'
content_hash: edca20b01a5a22d4d91d6cea77098cc31fe138c34389a4200ce041e6d9770107
breadcrumbs: []
parent: null
order: 55
license: null
---

# Conferencing app OAuth callback



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/conferencing/{app}/oauth/callback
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
  /v2/conferencing/{app}/oauth/callback:
    get:
      tags:
        - Conferencing
      summary: Conferencing app OAuth callback
      operationId: ConferencingController_save
      parameters:
        - name: state
          required: true
          in: query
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
        - name: code
          required: true
          in: query
          schema:
            type: string
      responses:
        '200':
          description: ''

````
