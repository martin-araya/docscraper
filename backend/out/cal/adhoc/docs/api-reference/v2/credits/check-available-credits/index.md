---
title: Check available credits
source_url: https://cal.com/docs/api-reference/v2/credits/check-available-credits
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.648005Z'
content_hash: e6ef29ed66f01e3a51275ed67cf2520fc2feb3ea528abde198428182ec87f1b3
breadcrumbs: []
parent: null
order: 76
license: null
---

# Check available credits

> Check if the authenticated user (or their org/team) has available credits and return the current balance. Third-party OAuth tokens require the `CREDITS_READ` scope.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/credits/available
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
  /v2/credits/available:
    get:
      tags:
        - Credits
      summary: Check available credits
      description: >-
        Check if the authenticated user (or their org/team) has available
        credits and return the current balance. Third-party OAuth tokens require
        the `CREDITS_READ` scope.
      operationId: CreditsController_getAvailableCredits
      parameters: []
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object

````
