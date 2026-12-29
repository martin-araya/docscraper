---
title: Delete all webhooks
source_url: https://cal.com/docs/api-reference/v2/deprecated:-platform-webhooks/delete-all-webhooks
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.658469Z'
content_hash: 056b91694ae8ba02bb83772754b3ca189f8bcd425bcc76d9d3b69cbcc1f14296
breadcrumbs: []
parent: null
order: 91
license: null
---

# Delete all webhooks

> <Warning>These endpoints are deprecated and will be removed in the future.</Warning>



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/oauth-clients/{clientId}/webhooks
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
  /v2/oauth-clients/{clientId}/webhooks:
    delete:
      tags:
        - 'Deprecated: Platform / Webhooks'
      summary: Delete all webhooks
      description: >-
        <Warning>These endpoints are deprecated and will be removed in the
        future.</Warning>
      operationId: OAuthClientWebhooksController_deleteAllOAuthClientWebhooks
      parameters:
        - name: x-cal-secret-key
          in: header
          description: OAuth client secret key
          required: true
          schema:
            type: string
        - name: clientId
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
                $ref: '#/components/schemas/DeleteManyWebhooksOutputResponseDto'
components:
  schemas:
    DeleteManyWebhooksOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: string
      required:
        - status
        - data

````
