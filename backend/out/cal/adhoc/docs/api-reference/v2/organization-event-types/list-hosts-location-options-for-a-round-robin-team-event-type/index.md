---
title: List hosts' location options for a round-robin team event type
source_url: https://cal.com/docs/api-reference/v2/organization-event-types/list-hosts-location-options-for-a-round-robin-team-event-type
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.760539Z'
content_hash: d8be1650195070370270cc8881ee0dc9c28e45360395fd0fb187c0fcedb4fec4
breadcrumbs: []
parent: null
order: 221
license: null
---

# List hosts' location options for a round-robin team event type

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Older versions do not have this endpoint.</Note>

Lists the event type's hosts, ordered by user id, each with the location stored for them (if any), their default conferencing app and the conferencing apps available to them (Cal Video plus the apps they have connected), named as the event type `locations` input names integrations. Use it to choose an integration location a host can actually use. Paginated: pass `pagination.nextCursor` as `cursor` for the next page. Only round-robin event types have host locations, and organizations that are platform customers can't use them. Required membership role: `team admin`. PBAC permission: `eventType.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/hosts/location-options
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
  /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/hosts/location-options:
    get:
      tags:
        - Organization Event Types
      summary: List hosts' location options for a round-robin team event type
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Older versions do not have this
        endpoint.</Note>


        Lists the event type's hosts, ordered by user id, each with the location
        stored for them (if any), their default conferencing app and the
        conferencing apps available to them (Cal Video plus the apps they have
        connected), named as the event type `locations` input names
        integrations. Use it to choose an integration location a host can
        actually use. Paginated: pass `pagination.nextCursor` as `cursor` for
        the next page. Only round-robin event types have host locations, and
        organizations that are platform customers can't use them. Required
        membership role: `team admin`. PBAC permission: `eventType.update`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: OrganizationsEventTypesController_2026_06_12_getHostLocationOptions
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2026-06-12. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2026-06-12'
            default: '2026-06-12'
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
        - name: eventTypeId
          required: true
          in: path
          description: >-
            Numeric event type ID or its UUID. Accepts the canonical UUID or its
            short-uuid (Flickr Base58) form, e.g. the one in an
            app.cal.com/links/{uuid} URL.
          schema:
            oneOf:
              - title: Numeric ID
                type: number
              - title: UUID or short UUID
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
        - required: false
          description: >-
            The `pagination.nextCursor` of the previous page. Omit for the first
            page.
          name: cursor
          in: query
          schema:
            minimum: 1
            type: string
        - required: false
          description: How many hosts to return.
          name: limit
          in: query
          schema:
            minimum: 1
            maximum: 100
            default: 10
            type: number
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HostLocationOptionsOutput_2026_06_12'
        '400':
          description: The event type is not round-robin, or the query is invalid.
        '403':
          description: >-
            The caller is not an admin of the team, or the organization is a
            platform customer.
        '404':
          description: >-
            No event type with this id in the team, or the caller is a team
            admin whose role lacks `eventType.update`; the two are not told
            apart.
components:
  schemas:
    HostLocationOptionsOutput_2026_06_12:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          type: array
          items:
            $ref: '#/components/schemas/HostLocationOptionsHostOutput_2026_06_12'
        pagination:
          $ref: '#/components/schemas/CursorPaginationMeta_2026_05_01'
      required:
        - status
        - data
        - pagination
    HostLocationOptionsHostOutput_2026_06_12:
      type: object
      properties:
        userId:
          type: number
          example: 101
        name:
          type: string
          nullable: true
          example: Alice Example
        avatarUrl:
          type: string
          nullable: true
          example: https://cal.com/avatar.png
        defaultConferencingApp:
          nullable: true
          enum:
            - cal-video
            - google-meet
            - zoom
            - whereby-video
            - whatsapp-video
            - webex-video
            - telegram-video
            - tandem
            - sylaps-video
            - skype-video
            - sirius-video
            - signal-video
            - shimmer-video
            - salesroom-video
            - roam-video
            - riverside-video
            - ping-video
            - office365-video
            - mirotalk-video
            - jitsi
            - jelly-video
            - jelly-conferencing
            - huddle
            - facetime-video
            - element-call-video
            - eightxeight-video
            - discord-video
            - demodesk-video
            - campfire-video
          type: string
          example: google-meet
          description: >-
            The host's default conferencing app, or null when it has none the
            API can name.
        location:
          nullable: true
          description: >-
            The location stored for this host, in the shape the event type's
            `hosts[].location` takes, or null when none is stored or the API has
            no shape for it. Bookings use it only while the event type's
            `enablePerHostLocations` is true; otherwise they use the event
            type's locations, and the stored location is kept for when it is
            turned back on.
          oneOf:
            - $ref: '#/components/schemas/InputHostAddressLocation_2026_06_12'
              title: Address
            - $ref: '#/components/schemas/InputHostLinkLocation_2026_06_12'
              title: Link
            - $ref: '#/components/schemas/InputIntegrationLocation_2024_06_14'
              title: Integration
            - $ref: '#/components/schemas/InputHostPhoneLocation_2026_06_12'
              title: Phone
        availableApps:
          description: >-
            Conferencing apps that can be set as this host's `integration`
            location: Cal Video, which every host can use, and the apps the host
            has connected, including Google Meet through Google Workspace
            delegation. Apps the API can't name are left out.
          type: array
          items:
            $ref: '#/components/schemas/HostAvailableAppOutput_2026_06_12'
      required:
        - userId
        - name
        - avatarUrl
        - defaultConferencingApp
        - location
        - availableApps
    CursorPaginationMeta_2026_05_01:
      type: object
      properties:
        nextCursor:
          type: string
          nullable: true
          description: >-
            Opaque cursor to fetch the next page. Pass this value as the
            `cursor` query parameter on the next request. `null` when `hasMore`
            is `false`.
          example: >-
            eyJ2IjoxLCJzb3J0VXVpZCI6IjAxOGY0YzJlLTNmMWEtN2FiYy05ZGVmLTAxMjM0NTY3ODlhYiJ9
        hasMore:
          type: boolean
          description: Whether more pages are available after this one.
          example: true
      required:
        - nextCursor
        - hasMore
    InputHostAddressLocation_2026_06_12:
      type: object
      properties:
        type:
          type: string
          example: address
          description: only allowed value for type is `address`
        address:
          type: string
          minLength: 1
          example: 123 Example St, City, Country
          maxLength: 500
      required:
        - type
        - address
    InputHostLinkLocation_2026_06_12:
      type: object
      properties:
        type:
          type: string
          example: link
          description: only allowed value for type is `link`
        link:
          type: string
          format: uri
          example: https://customvideo.com/join/123456
          maxLength: 2048
      required:
        - type
        - link
    InputIntegrationLocation_2024_06_14:
      type: object
      properties:
        type:
          type: string
          example: integration
          description: only allowed value for type is `integration`
        integration:
          enum:
            - cal-video
            - google-meet
            - zoom
            - whereby-video
            - whatsapp-video
            - webex-video
            - telegram-video
            - tandem
            - sylaps-video
            - skype-video
            - sirius-video
            - signal-video
            - shimmer-video
            - salesroom-video
            - roam-video
            - riverside-video
            - ping-video
            - office365-video
            - mirotalk-video
            - jitsi
            - jelly-video
            - jelly-conferencing
            - huddle
            - facetime-video
            - element-call-video
            - eightxeight-video
            - discord-video
            - demodesk-video
            - campfire-video
          type: string
          example: cal-video
      required:
        - type
        - integration
    InputHostPhoneLocation_2026_06_12:
      type: object
      properties:
        type:
          type: string
          example: phone
          description: only allowed value for type is `phone`
        phone:
          type: string
          example: '+37120993151'
          maxLength: 32
      required:
        - type
        - phone
    HostAvailableAppOutput_2026_06_12:
      type: object
      properties:
        integration:
          enum:
            - cal-video
            - google-meet
            - zoom
            - whereby-video
            - whatsapp-video
            - webex-video
            - telegram-video
            - tandem
            - sylaps-video
            - skype-video
            - sirius-video
            - signal-video
            - shimmer-video
            - salesroom-video
            - roam-video
            - riverside-video
            - ping-video
            - office365-video
            - mirotalk-video
            - jitsi
            - jelly-video
            - jelly-conferencing
            - huddle
            - facetime-video
            - element-call-video
            - eightxeight-video
            - discord-video
            - demodesk-video
            - campfire-video
          type: string
          example: google-meet
          description: >-
            The app as the event type `locations` input names it, so it can be
            set as the host's integration location.
        name:
          type: string
          example: Google Meet
      required:
        - integration
        - name

````
