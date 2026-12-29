---
title: Clear a host's limit for a pool
source_url: https://cal.com/docs/api-reference/v2/teams-booking-limit-pools/clear-a-hosts-limit-for-a-pool
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.911464Z'
content_hash: 10a9b3f0128ae70b1936c6f174fb1f4a23ca0d1e8df398bca80bdf99f321d0c6
breadcrumbs: []
parent: null
order: 425
license: null
---

# Clear a host's limit for a pool

> Returns the host to the pool's limits. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/teams/{teamId}/booking-limit-pools/{poolId}/hosts/{userId}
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
  /v2/teams/{teamId}/booking-limit-pools/{poolId}/hosts/{userId}:
    delete:
      tags:
        - Teams / Booking limit pools
      summary: Clear a host's limit for a pool
      description: >-
        Returns the host to the pool's limits. If accessed using an OAuth access
        token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: TeamsBookingLimitPoolsController_clearHost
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
        - name: userId
          required: true
          in: path
          description: User UUID; short UUID form is accepted too.
          schema:
            type: string
            format: uuid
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
