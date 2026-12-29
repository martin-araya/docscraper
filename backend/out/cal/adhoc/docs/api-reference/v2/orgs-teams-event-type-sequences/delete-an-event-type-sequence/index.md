---
title: Delete an event type sequence
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-event-type-sequences/delete-an-event-type-sequence
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.824933Z'
content_hash: 6a6eb4d73fa3373a521891e57895718f3fd4addecfa75563fd502d8a40146af3
breadcrumbs: []
parent: null
order: 309
license: null
---

# Delete an event type sequence

> Loops already booked stay: each of their segments is a normal booking of its event type. PBAC permission: `eventType.delete`. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/teams/{teamId}/event-type-sequences/{uid}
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
  /v2/organizations/{orgId}/teams/{teamId}/event-type-sequences/{uid}:
    delete:
      tags:
        - Orgs / Teams / Event Type Sequences
      summary: Delete an event type sequence
      description: >-
        Loops already booked stay: each of their segments is a normal booking of
        its event type. PBAC permission: `eventType.delete`. If accessed using
        an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: OrganizationsTeamsEventTypeSequencesController_delete
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: false
          schema:
            type: string
        - name: x-cal-secret-key
          in: header
          description: For platform customers - OAuth client secret key
          required: false
          schema:
            type: string
        - name: x-cal-client-id
          in: header
          description: For platform customers - OAuth client ID
          required: false
          schema:
            type: string
        - name: uid
          required: true
          in: path
          description: The sequence's `uid`.
          schema:
            type: string
            format: uuid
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
        - name: orgId
          required: true
          in: path
          schema:
            type: number
      responses:
        '204':
          description: ''

````
