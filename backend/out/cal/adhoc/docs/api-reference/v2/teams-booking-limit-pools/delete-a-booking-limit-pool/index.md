---
title: Delete a booking limit pool
source_url: https://cal.com/docs/api-reference/v2/teams-booking-limit-pools/delete-a-booking-limit-pool
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.912824Z'
content_hash: 56ac25abcd027ec6f841892d1113b4b04e1aad4ccbfb1cb9804be16a8a5fcba4
breadcrumbs: []
parent: null
order: 427
license: null
---

# Delete a booking limit pool

> Deletes the pool and the hosts' own limits for it. Its event types go back to their own per-host settings. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/teams/{teamId}/booking-limit-pools/{poolId}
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
  /v2/teams/{teamId}/booking-limit-pools/{poolId}:
    delete:
      tags:
        - Teams / Booking limit pools
      summary: Delete a booking limit pool
      description: >-
        Deletes the pool and the hosts' own limits for it. Its event types go
        back to their own per-host settings. If accessed using an OAuth access
        token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: TeamsBookingLimitPoolsController_delete
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: teamId
          required: true
          in: path
          description: >-
            The team's uuid (preferred), its short-uuid (Flickr Base58) form, or
            its numeric id.
          schema:
            anyOf:
              - type: string
              - type: number
        - name: poolId
          required: true
          in: path
          description: Pool UUID; short UUID form is accepted too.
          schema:
            type: string
            format: uuid
      responses:
        '204':
          description: ''

````
