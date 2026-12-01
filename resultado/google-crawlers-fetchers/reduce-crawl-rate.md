---
title: Reduce la frecuencia de rastreo de Google
source_url: https://developers.google.com/crawling/docs/crawlers-fetchers/reduce-crawl-rate?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.647765Z'
content_hash: c8ec037e3b285583bf479a49e6dcee7bf20510740e47b9c2d58e74836d781960
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Reduce la frecuencia de rastreo de Google <a id="reduce-the-google-crawl-rate"></a>


  La infraestructura del rastreador de Google tiene algoritmos sofisticados para determinar la frecuencia de rastreo óptima de un sitio. Nuestro objetivo es rastrear la mayor cantidad posible de páginas de tu sitio en cada visita sin sobrecargar el servidor. En algunos casos, el rastreo que hace Google de tu sitio puede ocasionar una
  carga crítica en la infraestructura o generar costos no deseados durante una interrupción. Para solucionar este problema, puedes reducir la cantidad de solicitudes que realizan los rastreadores de Google.
## Comprende la causa del aumento repentino del rastreo <a id="understand-the-cause-of-the-sharp-increase-in-crawling"></a>


  Un aumento abrupto en el rastreo puede deberse a ineficiencias de la estructura de tu sitio o a otro tipo de problemas con él. Según los informes que recibimos en el pasado, las causas más comunes son las siguientes:
- Configuración ineficiente de las URLs en el sitio, que suele deberse a una funcionalidad
    específica del sitio:

  - Navegación por facetas o alguna otra función de ordenamiento y filtrado
  - Un calendario con muchas URLs para fechas específicas
- 
    [Una segmentación de anuncios dinámicos de búsqueda](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors?hl=es-419#adsbot)
  


  Te recomendamos que consultes con tu empresa de hosting y que revises los registros de acceso recientes de tu servidor para comprender la fuente del tráfico y ver si se ajusta a alguna de estas causas comunes del aumento repentino del rastreo. Luego, consulta nuestras guías sobre [cómo administrar el rastreo de URLs de navegación por facetas](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation?hl=es-419) y [cómo optimizar la eficiencia del rastreo](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors?hl=es-419#improve_crawl_efficiency).
## Reduce de forma urgente el tráfico del rastreador (para emergencias) <a id="urgently-reduce-crawler-traffic-for-emergencies"></a>


  Para reducir la frecuencia de rastreo de manera urgente durante un período breve (por ejemplo, un par de horas, o uno o dos días), devuelve códigos de estado de respuesta HTTP `500`, `503` o `429`, en lugar del código `200`, a las solicitudes de rastreo.

  Cuando la infraestructura de rastreo de Google encuentra una cantidad significativa de URLs con
  códigos de estado de respuesta HTTP `500`, `503` o `429` (por ejemplo, si [inhabilitaste tu sitio web](https://developers.google.com/search/docs/crawling-indexing/pause-online-business?hl=es-419)), ocurre lo siguiente:
- 
    **Reduce la frecuencia de rastreo de tu sitio en todo el nombre de host** (por ejemplo,
    `subdomain.example.com`), incluidas las URLs que devuelven errores y las que
    devuelven contenido.
  
- 
    **Aumenta automáticamente la frecuencia de rastreo de nuevo** una vez que se reduce la cantidad de estos errores.
  


  Cuando devuelvas un código de estado `503` o `429`, también puedes incluir un encabezado HTTP `Retry-After` (como se define en [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after)) para indicar cuándo los rastreadores de Google pueden volver a intentar la solicitud, ya sea con un retraso en segundos o con una fecha y hora UTC absolutas:
- **Un retraso en segundos:**
    HTTP/1.1 503 Service Unavailable
Retry-After: 120
- **Una fecha y hora UTC absolutas:**
    HTTP/1.1 503 Service Unavailable
Retry-After: Wed, 21 Oct 2026 07:28:00 GMT

## Solicitudes excepcionales para reducir la frecuencia de rastreo <a id="exceptional-requests-to-reduce-crawl-rate"></a>


  Si, debido a tu infraestructura, no puedes mostrar errores a los rastreadores de Google,
  [envía una solicitud especial](https://search.google.com/search-console/googlebot-report?hl=es-419)
  para informar un problema con una frecuencia de rastreo inusualmente alta, en la que menciones la frecuencia óptima para tu sitio. No puedes solicitar un aumento en la frecuencia de rastreo, y la evaluación y concreción de la solicitud puede tardar varios días.