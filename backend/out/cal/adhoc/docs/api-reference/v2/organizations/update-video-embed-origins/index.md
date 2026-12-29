---
title: Update video embed origins
source_url: https://cal.com/docs/api-reference/v2/organizations/update-video-embed-origins
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.772739Z'
content_hash: 95cd0c219b69661126e4182ed67f8c865423ead5096f71181fc06608f54e7b8c
breadcrumbs: []
parent: null
order: 236
license: null
---

# Update video embed origins

> Requires organization.update on this organization and accepted membership. Legacy organization owners and admins retain access. Tokens expire after at most 15 minutes, capped at the booking join deadline. Removing a domain affects new iframe loads and new tokens. https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/video-embed-origins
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
  /v2/organizations/{orgId}/video-embed-origins:
    patch:
      tags:
        - Organizations
      summary: Update video embed origins
      description: >-
        Requires organization.update on this organization and accepted
        membership. Legacy organization owners and admins retain access. Tokens
        expire after at most 15 minutes, capped at the booking join deadline.
        Removing a domain affects new iframe loads and new tokens.
        https://cal.com/docs/api-reference/v2/access-control
      operationId: VideoEmbedOriginsController_update
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          description: Organization ID
          schema:
            type: number
            example: 1
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/VideoEmbedOriginsInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoEmbedOriginsOutput'
        '400':
          description: Invalid exact origin
        '401':
          description: Authentication required
        '404':
          description: Organization not found or inaccessible
components:
  schemas:
    VideoEmbedOriginsInput:
      type: object
      properties:
        origins:
          description: >-
            Complete replacement list of at most 5 exact HTTPS origins, each at
            most 300 characters, or HTTP loopback origins with explicit ports
            for local development. Empty disables new tokens.
          example:
            - https://emr.example.com
          maxItems: 5
          type: array
          items:
            type: string
      required:
        - origins
    VideoEmbedOriginsOutput:
      type: object
      properties:
        status:
          type: string
          description: Request status
          enum:
            - success
          example: success
        data:
          description: Organization video embed origins
          example:
            origins:
              - https://emr.example.com
          allOf:
            - $ref: '#/components/schemas/VideoEmbedOriginsDataOutput'
      required:
        - status
        - data
    VideoEmbedOriginsDataOutput:
      type: object
      properties:
        origins:
          description: Configured organization video embed origins
          example:
            - https://emr.example.com
          type: array
          items:
            type: string
      required:
        - origins

````
