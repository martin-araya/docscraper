---
title: Delete your workflow
source_url: https://cal.com/docs/api-reference/v2/workflows/delete-your-workflow
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.955396Z'
content_hash: 7784c374bd83c8b6eab12edd0926ea695dafc519836058899be493af3d6f38d4
breadcrumbs: []
parent: null
order: 487
license: null
---

# Delete your workflow

> Delete an event-type workflow owned by the authenticated user. Not available to third-party OAuth access tokens.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/workflows/{workflowId}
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
  /v2/workflows/{workflowId}:
    delete:
      tags:
        - Workflows
      summary: Delete your workflow
      description: >-
        Delete an event-type workflow owned by the authenticated user. Not
        available to third-party OAuth access tokens.
      operationId: UserWorkflowsController_deleteWorkflow
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2026-09-22 to use this version of the workflow
            endpoints.
          required: true
          schema:
            type: string
            example: '2026-09-22'
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: workflowId
          required: true
          in: path
          schema:
            type: number
      responses:
        '200':
          description: ''

````
