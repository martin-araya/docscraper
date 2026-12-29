---
title: Get video embed origins
source_url: https://cal.com/docs/api-reference/v2/organizations/get-video-embed-origins
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.772292Z'
content_hash: 15037616511b4276e7234b3e6bbc24f6d3a82642b7d391cd9d7cde803d077c53
breadcrumbs: []
parent: null
order: 235
license: null
---

# Get video embed origins

> Requires organization.update on this organization and accepted membership. Legacy organization owners and admins retain access. https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/video-embed-origins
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
    get:
      tags:
        - Organizations
      summary: Get video embed origins
      description: >-
        Requires organization.update on this organization and accepted
        membership. Legacy organization owners and admins retain access.
        https://cal.com/docs/api-reference/v2/access-control
      operationId: VideoEmbedOriginsController_list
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoEmbedOriginsOutput'
        '401':
          description: Authentication required
        '404':
          description: Organization not found or inaccessible
components:
  schemas:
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
