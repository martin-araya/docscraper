---
title: Refresh API Key
source_url: https://cal.com/docs/api-reference/v2/api-keys/refresh-api-key
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.599984Z'
content_hash: 7cef729ab174f84be74b24a27f44e71abf51d62825ab2ac0357be074a0362900
breadcrumbs: []
parent: null
order: 5
license: null
---

# Refresh API Key

> Generate a new API key and delete the current one. Provide API key to refresh as a Bearer token in the Authorization header (e.g. "Authorization: Bearer <apiKey>").



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/api-keys/refresh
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
  /v2/api-keys/refresh:
    post:
      tags:
        - Api Keys
      summary: Refresh API Key
      description: >-
        Generate a new API key and delete the current one. Provide API key to
        refresh as a Bearer token in the Authorization header (e.g.
        "Authorization: Bearer <apiKey>").
      operationId: ApiKeysController_refresh
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RefreshApiKeyInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RefreshApiKeyOutput'
components:
  schemas:
    RefreshApiKeyInput:
      type: object
      properties:
        apiKeyDaysValid:
          type: number
          minimum: 1
          description: >-
            For how many days is managed organization api key valid. Defaults to
            30 days. Maximum 365 days: a higher value is rejected with 400.
          example: 60
          default: 30
          maximum: 365
        apiKeyNeverExpires:
          type: boolean
          description: >-
            Deprecated: use apiKeyDaysValid instead. When true, the api key
            expires after 365 days.
          example: false
          deprecated: true
    RefreshApiKeyOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ApiKeyOutput'
      required:
        - status
        - data
    ApiKeyOutput:
      type: object
      properties:
        apiKey:
          type: string
      required:
        - apiKey

````
