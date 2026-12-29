---
title: Save Stripe credentials
source_url: https://cal.com/docs/api-reference/v2/stripe/save-stripe-credentials
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.895719Z'
content_hash: 27c757c41d11fbc2e730b1b8b3f517c4f0c85dc1748b590bf12e4cdd10339713
breadcrumbs: []
parent: null
order: 411
license: null
---

# Save Stripe credentials



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/stripe/save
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
  /v2/stripe/save:
    get:
      tags:
        - Stripe
      summary: Save Stripe credentials
      operationId: StripeController_save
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/StripCredentialsSaveOutputResponseDto'
components:
  schemas:
    StripCredentialsSaveOutputResponseDto:
      type: object
      properties:
        url:
          type: string
      required:
        - url

````
