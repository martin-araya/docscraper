---
title: Get routing forms by status
source_url: https://cal.com/docs/api-reference/v2/insights/get-routing-forms-by-status
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.729312Z'
content_hash: 5dcb350f28c69eb1f4bbda57f69e7e32a32fb6cace3faa8a871d5ef2466d4c0a
breadcrumbs: []
parent: null
order: 182
license: null
---

# Get routing forms by status

> Get routing form response counts by booking status for user, team, or organization insights.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/insights/routings/forms-by-status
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
  /v2/insights/routings/forms-by-status:
    post:
      tags:
        - Insights
      summary: Get routing forms by status
      description: >-
        Get routing form response counts by booking status for user, team, or
        organization insights.
      operationId: InsightsController_getRoutingFormsByStatus
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RoutingInsightsBaseInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetInsightsRoutingFormsByStatusOutput'
components:
  schemas:
    RoutingInsightsBaseInput:
      type: object
      properties:
        scope:
          type: string
          enum:
            - user
            - team
            - org
          example: user
        selectedTeamId:
          type: number
          description: Team ID for team-scoped routing insights
          example: 12
        startDate:
          type: string
          description: Inclusive start date for routing insights
          example: '2024-01-01'
        endDate:
          type: string
          description: Inclusive end date for routing insights
          example: '2024-01-31'
        columnFilters:
          type: array
          description: >-
            Data-table column filters (discriminated union by type: ss, ms, t,
            n, dr). Date range filters use id=createdAt.
          example:
            - id: createdAt
              value:
                type: dr
                data:
                  startDate: '2024-01-01'
                  endDate: '2024-01-31'
                  preset: custom
          items:
            type: object
            properties:
              id:
                type: string
              value:
                type: object
                properties:
                  type:
                    type: string
                    enum:
                      - ss
                      - ms
                      - t
                      - 'n'
                      - dr
                  data:
                    type: object
      required:
        - scope
        - startDate
        - endDate
    GetInsightsRoutingFormsByStatusOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          nullable: true
          type: object
          allOf:
            - $ref: '#/components/schemas/InsightsRoutingFormsByStatusDataOutput'
      required:
        - status
        - data
    InsightsRoutingFormsByStatusDataOutput:
      type: object
      properties:
        total:
          type: number
          example: 100
        totalWithoutBooking:
          type: number
          example: 25
        totalWithBooking:
          type: number
          example: 75
      required:
        - total
        - totalWithoutBooking
        - totalWithBooking

````
