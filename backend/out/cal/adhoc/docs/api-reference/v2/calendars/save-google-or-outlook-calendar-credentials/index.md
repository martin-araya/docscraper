---
title: Save Google or Outlook calendar credentials
source_url: https://cal.com/docs/api-reference/v2/calendars/save-google-or-outlook-calendar-credentials
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.634247Z'
content_hash: 2a9c14e1c19f65c722b83acdbc44d520e752f882a5e28b63b3d02a70e23ff1d1
breadcrumbs: []
parent: null
order: 53
license: null
---

# Save Google or Outlook calendar credentials



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/calendars/{calendar}/save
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
  /v2/calendars/{calendar}/save:
    get:
      tags:
        - Calendars
      summary: Save Google or Outlook calendar credentials
      operationId: CalendarsController_save
      parameters:
        - name: state
          required: true
          in: query
          schema:
            type: string
        - name: code
          required: true
          in: query
          schema:
            type: string
        - name: calendar
          required: true
          in: path
          schema:
            enum:
              - office365
              - google
            type: string
      responses:
        '200':
          description: ''

````
