---
title: List your Discover favorites
source_url: https://cal.com/docs/api-reference/v2/discover/list-your-discover-favorites
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.665496Z'
content_hash: a57925e01765e0ee33da712d2d77d6d6ccaecfbb1f2fbb55f26f926263f9f848
breadcrumbs: []
parent: null
order: 100
license: null
---

# List your Discover favorites



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/discover/favorites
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
  /v2/discover/favorites:
    get:
      tags:
        - Discover
      summary: List your Discover favorites
      operationId: DiscoverFavoritesController_listFavorites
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
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ListDiscoverFavoritesOutputResponseDto'
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
components:
  schemas:
    ListDiscoverFavoritesOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
        data:
          $ref: '#/components/schemas/ListDiscoverFavoritesData'
      required:
        - status
        - data
    ListDiscoverFavoritesData:
      type: object
      properties:
        favorites:
          type: array
          items:
            $ref: '#/components/schemas/DiscoverFavoriteOutput'
      required:
        - favorites
    DiscoverFavoriteOutput:
      type: object
      properties:
        listingId:
          type: number
          example: 12
          description: The Discover listing id.
        service:
          type: string
          example: Deep tissue massage
          description: The service's name, as its card shows it.
        provider:
          type: string
          nullable: true
          example: Riverside Massage
          description: The provider's name; null when the listing shows none.
        priceInCents:
          type: number
          nullable: true
          example: 9000
          description: >-
            The price in the currency's minor unit; null when no price is
            listed, which is not free.
        currency:
          type: string
          example: usd
          description: The price's ISO 4217 currency code.
        price:
          type: string
          example: $90.00
          description: >-
            The price as the card shows it: a formatted amount, `free`, or `not
            listed`.
        newClientDiscountPercent:
          type: number
          nullable: true
          example: 15
          description: >-
            The discount, in percent, a new client gets when booking through
            Discover; null when none.
        rating:
          type: number
          nullable: true
          example: 4.8
          description: The provider's aggregate rating out of 5; null when unrated.
        reviewCount:
          type: number
          nullable: true
          example: 132
          description: How many reviews the rating is based on; null when unrated.
        verified:
          type: boolean
          example: true
          description: Whether the provider is verified.
        durationMinutes:
          type: number
          example: 60
          description: The service's length in minutes.
        online:
          type: boolean
          example: false
          description: Whether the service is online rather than at a place.
        city:
          type: string
          nullable: true
          example: Austin
          description: >-
            The city the card shows; null for an online listing or one whose
            city is not shown.
        neighborhood:
          type: string
          nullable: true
          example: Zilker
          description: >-
            The neighborhood the card shows; null when none, or when city is
            null.
        timeZone:
          type: string
          nullable: true
          example: America/Chicago
          description: The business's IANA time zone; null when unknown.
        category:
          type: string
          description: The saved service's Discover category.
        subcategory:
          type: string
          nullable: true
        headline:
          type: string
          nullable: true
          description: The provider's public listing headline.
        bookingUrl:
          type: string
          nullable: true
          description: The service's attributed booking URL.
        username:
          type: string
          nullable: true
          description: >-
            The provider's Cal.com username, the same as username on `GET
            /v2/contacts/recently-met`; null when a team offers the service or
            when that username, looked up from the user's account, would not
            reach the provider.
          example: keys-studio
      required:
        - listingId
        - service
        - provider
        - priceInCents
        - currency
        - price
        - newClientDiscountPercent
        - rating
        - reviewCount
        - verified
        - durationMinutes
        - online
        - city
        - neighborhood
        - timeZone
        - category
        - subcategory
        - headline
        - bookingUrl
        - username

````
