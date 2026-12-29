---
title: List hosts available for an authorized override
source_url: https://cal.com/docs/api-reference/v2/slots/list-hosts-available-for-an-authorized-override
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.892450Z'
content_hash: 96e418fc5cb21474e5df8acfd94ca55830275aa8ae26e8270048e25399ea0e08
breadcrumbs: []
parent: null
order: 406
license: null
---

# List hosts available for an authorized override



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/slots/host-override-options/{eventTypeId}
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
  /v2/slots/host-override-options/{eventTypeId}:
    get:
      tags:
        - Slots
      summary: List hosts available for an authorized override
      operationId: SlotsController_2024_09_04_getHostOverrideOptions
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2024-09-04. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2024-09-04'
            default: '2024-09-04'
        - name: eventTypeId
          required: true
          in: path
          schema:
            type: number
        - name: search
          required: false
          in: query
          schema:
            type: string
        - name: afterUserId
          required: false
          in: query
          schema:
            type: number
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
                required:
                  - status
                  - data
                properties:
                  status:
                    enum:
                      - success
                    type: string
                  data:
                    type: object
                    required:
                      - canChooseHost
                      - hosts
                      - nextCursor
                      - defaultHostUserId
                    properties:
                      canChooseHost:
                        type: boolean
                      hosts:
                        type: array
                        maxItems: 50
                        items:
                          type: object
                          required:
                            - id
                            - name
                            - username
                            - avatarUrl
                          properties:
                            id:
                              type: number
                            name:
                              type: string
                              nullable: true
                            username:
                              type: string
                              nullable: true
                            avatarUrl:
                              type: string
                              nullable: true
                            groupId:
                              type: string
                              nullable: true
                      hostGroups:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: string
                            name:
                              type: string
                          required:
                            - id
                            - name
                      nextCursor:
                        type: number
                        nullable: true
                      defaultHostUserId:
                        type: number
                        nullable: true

````
