---
title: Feedfetcher
source_url: https://developers.google.com/crawling/docs/crawlers-fetchers/feedfetcher?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.649692Z'
content_hash: 8964e56c12127d8bb5a12545ceb25bf139ecc766f0bb060c62462962ac9fb0b5
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Feedfetcher <a id="feedfetcher"></a>


  Feedfetcher es la forma que tiene Google de rastrear feeds RSS o Atom para
  [Google Noticias](https://play.google.com/store/apps/details?id=com.google.android.apps.magazines&hl=es-419)
  y [WebSub](https://en.wikipedia.org/wiki/WebSub).
  Feedfetcher almacena y actualiza periódicamente los feeds que solicitan los usuarios de una app o
  de un servicio. Solo los feeds de podcasts se indexan en la Búsqueda de Google. Sin embargo, si un feed no cumple con las especificaciones [Atom](https://www.rfc-editor.org/rfc/rfc4287.txt) o [RSS](https://cyber.harvard.edu/rss/rss.html), es posible que igual se indexe. Estas son algunas respuestas a las preguntas más frecuentes sobre cómo funciona este recolector de feeds controlado por el usuario.
## ¿Cómo solicito que Google no recupere algunos (o ninguno) de los feeds de mi sitio? <a id="how-do-i-request-that-google-not-retrieve-some-or-all-of-my-sites-feeds"></a>


  Cuando los usuarios agregan un servicio o una app que utiliza datos de Feedfetcher, Feedfetcher de Google intenta obtener el contenido del feed para poder mostrarlo. Debido a que las solicitudes de Feedfetcher provienen de acciones explícitas de usuarios y no de rastreadores automáticos, Feedfetcher ignora las reglas de robots.txt.

  Si tu feed está disponible a nivel público, Google no puede evitar que los usuarios accedan a él. Una forma de solucionar este problema es configurar tu sitio para que le muestre un mensaje de error de estado `404`, `410` o de otro tipo al usuario-agente de `Feedfetcher-Google`.
Si tu feed lo proporciona un blog o un servicio de alojamiento de sitio, comunícate directamente con ese servicio para que restrinja el acceso a tu feed.
## ¿Con qué frecuencia recuperará mis feeds Feedfetcher? <a id="how-often-will-feedfetcher-retrieve-my-feeds"></a>


  En promedio, Feedfetcher no debería recuperar feeds de la mayoría de los sitios más de una vez por hora. Es posible que se recuperen más seguido los feeds de aquellos sitios que se actualizan con mayor frecuencia. No obstante, ten en cuenta que, debido a los retrasos de red, es posible que aparezca brevemente Feedfetcher para recuperar tus feeds con mayor frecuencia.
## ¿Por qué Feedfetcher intenta descargar vínculos incorrectos de mi servidor o de un dominio que no existe? <a id="why-is-feedfetcher-trying-to-download-incorrect-links-from-my-server,-or-from-a-domain-that-doesnt-exist"></a>


  Feedfetcher recupera los feeds cuando lo solicitan los servicios o apps que instalan los usuarios. Es posible que un usuario haya solicitado la URL de un feed que no existe.
## ¿Por qué Feedfetcher descarga información de mi servidor web "secreto"? <a id="why-is-feedfetcher-downloading-information-from-my-secret-web-server"></a>


  Feedfetcher recupera los feeds cuando lo solicitan los servicios o apps que instalan los usuarios. Es posible que la solicitud provenga de un usuario que conoce tu servidor "secreto" o que lo haya ingresado por error.
## ¿Por qué Feedfetcher no obedece a mi archivo robots.txt? <a id="robots"></a>


  Feedfetcher solo recupera los feeds después de que los usuarios inician explícitamente un servicio o una app que solicita datos de un feed. Feedfetcher se comporta como un agente directo del usuario y no como un robot. Por lo tanto, omite las entradas de robots.txt. Dado que Feedfetcher actúa como un agente para varios usuarios, conserva el ancho de banda solicitando feeds comunes solo una vez para todos los usuarios que realizaron la solicitud del feed a través de una app o de un servicio. Los feeds comunes son [RSS](https://en.wikipedia.org/wiki/RSS) y [Atom](https://en.wikipedia.org/wiki/Atom_(Web_standard)).

  Puedes evitar que Feedfetcher rastree tu sitio configurando el servidor para que muestre un mensaje de error de estado `404`, `410` o de otro tipo al usuario-agente de `Feedfetcher-Google`.
## ¿Por qué hay visitas de varios equipos en Google.com y todos tienen a Feedfetcher como usuario-agente? <a id="why-are-there-visits-from-multiple-machines-at-google.com,-all-with-user-agent-feedfetcher"></a>


  Feedfetcher fue diseñado para distribuirse en varios equipos con el fin de mejorar el rendimiento y ajustarse al crecimiento de la Web. Para reducir el uso del ancho de banda, se utilizan los equipos que suelen estar ubicados cerca de los sitios que recuperan en la red.
## ¿Puedes decirme las direcciones IP desde las que Feedfetcher realiza solicitudes para poder filtrar mis registros? <a id="can-you-tell-me-the-ip-addresses-from-which-feedfetcher-makes-requests-so-that-i-can-filter-my-logs"></a>


  Las direcciones IP que usa Feedfetcher se incluyen en el objeto [user-triggered-fetchers-google.json](https://developers.google.com/static/crawling/ipranges/user-triggered-fetchers-google.json?hl=es-419).
## ¿Por qué Feedfetcher descarga la misma página de mi sitio varias veces? <a id="why-is-feedfetcher-downloading-the-same-page-on-my-site-multiple-times"></a>


  Por lo general, durante una recuperación de feed determinada, Feedfetcher descarga solo una copia de cada archivo de tu sitio. En raras ocasiones, los equipos se detienen y se reinician, lo que provoca que se vuelvan a recuperar páginas que se visitaron recientemente.
## ¿Qué tipos de vínculos rastrea Feedfetcher? <a id="what-kinds-of-links-does-feedfetcher-crawl"></a>


  A diferencia de los rastreadores web normales, Feedfetcher no descubre vínculos para rastrear; en cambio, rastrea una sola URL que le proporcionan los usuarios de un servicio o una app que utiliza Feedfetcher.
## No encuentro la respuesta a mi pregunta sobre Feedfetcher. ¿Dónde puedo obtener más ayuda? <a id="my-feedfetcher-question-isnt-answered-here.-where-can-i-get-more-help"></a>

Si aún tienes problemas, publica tu pregunta en el [foro](https://support.google.com/webmasters/community?hl=es-419) de la Central de la Búsqueda de Google.