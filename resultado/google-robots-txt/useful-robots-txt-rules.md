---
title: Reglas útiles de robots.txt
source_url: https://developers.google.com/crawling/docs/robots-txt/useful-robots-txt-rules?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.645405Z'
content_hash: 96fc12d481eedadc2c5936740644d689dcf0c0be8e09a6746490835f4289efa0
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Reglas útiles de robots.txt <a id="useful-robots.txt-rules"></a>

A continuación, detallamos algunas reglas comunes de robots.txt que pueden resultarte útiles:
```mermaid
block-beta
columns 2
  h_0["<b>Reglas útiles</b>"]
  h_1["<b>-</b>"]
  c_0_0["Inhabilitar el rastreo de todo el sitio"]
  c_0_1["Ten en cuenta que, en determinadas situaciones, se pueden indexar las URL del sitio, incluso si no se las rastreó. Us..."]
  c_1_0["Permitir el rastreo de todo un sitio (con una regla `Disallow` vacía)"]
  c_1_1["Esto permite explícitamente que todos los rastreadores accedan a todo el sitio. Es funcionalmente equivalente a no te..."]
  c_2_0["Inhabilita el rastreo de un directorio y su contenido."]
  c_2_1["Agrega una barra inclinada al nombre del directorio para inhabilitar el rastreo de un directorio completo. User-agent..."]
  c_3_0["Inhabilitar el rastreo de una sola página web"]
  c_3_1["Por ejemplo, inhabilita la página `useless_file.html` ubicada en `https://example.com/useless_file.html`, y `other_us..."]
  c_4_0["Inhabilitar el rastreo de todo el sitio, excepto de un subdirectorio"]
  c_4_1["Los rastreadores solo pueden acceder al subdirectorio `public`. User-agent: \* Disallow: / Allow: /public/"]
  c_5_0["Permitir acceso a un solo rastreador"]
  c_5_1["Solo `Googlebot-News` puede rastrear todo el sitio. User-agent: Googlebot-News Allow: / User-agent: \* Disallow: /"]
  c_6_0["Permitir acceso a todos los rastreadores excepto uno"]
  c_6_1["`Unnecessarybot` no puede rastrear el sitio, pero todos los demás bots sí. User-agent: Unnecessarybot Disallow: / Use..."]
  c_7_0["Inhabilitar el rastreo de todo el sitio, pero permitir `Storebot-Google`"]
  c_7_1["Esta implementación oculta tus páginas de los resultados de la Búsqueda de Google, pero el rastreador web `Storebot-G..."]
  c_8_0["Bloquear todas las imágenes de tu sitio en Google (incluye todos los lugares en los que se muestran imágenes en Googl..."]
  c_8_1["Google no puede indexar imágenes ni videos sin rastrearlos. User-agent: Googlebot-Image Disallow: /"]
  c_9_0["Bloquear el uso de una imagen específica en Google Imágenes"]
  c_9_1["Por ejemplo, inhabilita la imagen `dogs.jpg`. User-agent: Googlebot-Image Disallow: /images/dogs.jpg"]
  c_10_0["Inhabilitar el rastreo de archivos de un tipo de archivo específico"]
  c_10_1["Por ejemplo, inhabilita el rastreo de todos los archivos `.gif`. User-agent: Googlebot Disallow: /\*.gif$"]
  c_11_0["Usa los comodines `*` y `$` para hacer coincidir las URLs que terminan con una cadena específica"]
  c_11_1["Por ejemplo, inhabilita todos los archivos `.xls`: User-agent: Googlebot Disallow: /\*.xls$"]
  c_12_0["Combinar varios usuarios-agentes en un solo grupo"]
  c_12_1["Consolidar las reglas de varios rastreadores en un solo grupo hace que el archivo sea más corto y más fácil de admini..."]
```

| Reglas útiles |  |
|---|---|
| Inhabilitar el rastreo de todo el sitio | Ten en cuenta que, en determinadas situaciones, se pueden indexar las URL del sitio, incluso           si no se las rastreó.                   User-agent: \* Disallow: / |
| Permitir el rastreo de todo un sitio (con una regla `Disallow` vacía) | Esto permite explícitamente que todos los rastreadores accedan a todo el sitio. Es funcionalmente equivalente a no tener ningún archivo robots.txt o usar una regla `` Allow: / ``.          User-agent: \* Disallow: |
| Inhabilita el rastreo de un directorio y su contenido. | Agrega una barra inclinada al nombre del directorio para inhabilitar el rastreo de un directorio completo.                   User-agent: \* Disallow: /calendar/ Disallow: /junk/ Disallow: /books/fiction/contemporary/ |
| Inhabilitar el rastreo de una sola página web | Por ejemplo, inhabilita la página `useless_file.html` ubicada en `https://example.com/useless_file.html`, y `other_useless_file.html` en el directorio `junk`.          User-agent: \* Disallow: /useless\_file.html Disallow: /junk/other\_useless\_file.html |
| Inhabilitar el rastreo de todo el sitio, excepto de un subdirectorio | Los rastreadores solo pueden acceder al subdirectorio `public`. User-agent: \* Disallow: / Allow: /public/ |
| Permitir acceso a un solo rastreador | Solo `Googlebot-News` puede rastrear todo el sitio. User-agent: Googlebot-News Allow: /  User-agent: \* Disallow: / |
| Permitir acceso a todos los rastreadores excepto uno | `Unnecessarybot` no puede rastrear el sitio, pero todos los demás bots sí. User-agent: Unnecessarybot Disallow: /  User-agent: \* Allow: / |
| Inhabilitar el rastreo de todo el sitio, pero permitir `Storebot-Google` | Esta implementación oculta tus páginas de los resultados de la Búsqueda de Google, pero el rastreador web `Storebot-Google` puede analizarlas para mostrar tus productos en Google Shopping.          User-agent: \* Disallow: /  User-agent: Storebot-Google Allow: / |
| Bloquear todas las imágenes de tu sitio en Google (incluye todos los lugares en los que se muestran imágenes en Google, como Google Imágenes y Descubre) | Google no puede indexar imágenes ni videos sin rastrearlos. User-agent: Googlebot-Image Disallow: / |
| Bloquear el uso de una imagen específica en Google Imágenes | Por ejemplo, inhabilita la imagen `dogs.jpg`. User-agent: Googlebot-Image Disallow: /images/dogs.jpg |
| Inhabilitar el rastreo de archivos de un tipo de archivo específico | Por ejemplo, inhabilita el rastreo de todos los archivos `.gif`. User-agent: Googlebot Disallow: /\*.gif$ |
| Usa los comodines `*` y `$` para hacer coincidir las URLs que terminan con una cadena específica | Por ejemplo, inhabilita todos los archivos `.xls`: User-agent: Googlebot Disallow: /\*.xls$ |
| Combinar varios usuarios-agentes en un solo grupo | Consolidar las reglas de varios rastreadores en un solo grupo hace que el archivo sea más corto y más fácil de administrar, ya que todas las reglas del grupo se aplican a cada usuario-agente que se enumera. Esto equivale a enumerar los usuarios-agentes dos veces con las reglas respectivas.          User-agent: Googlebot User-agent: Storebot-Google Allow: /cats Disallow: / |
