---
title: Clear my booking limits
source_url: https://cal.com/docs/api-reference/v2/me/clear-my-booking-limits
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.736527Z'
content_hash: 6dec9286ee6a613c02ed3481a502a5786af94665f1be211703d39f231cc4225a
breadcrumbs: []
parent: null
order: 191
license: null
---

# Clear my booking limits

> Removes all of the authenticated user's global booking limits. Only available to organization members — non-org accounts receive a 403. If accessed using an OAuth access token, the `PROFILE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/me/booking-limits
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
  /v2/me/booking-limits:
    delete:
      tags:
        - Me
      summary: Clear my booking limits
      description: >-
        Removes all of the authenticated user's global booking limits. Only
        available to organization members — non-org accounts receive a 403. If
        accessed using an OAuth access token, the `PROFILE_WRITE` scope is
        required.
      operationId: MeController_clearMyBookingLimits
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '204':
          description: ''

````
