---
title: Lista de recuperadores generados por el usuario de Google
source_url: https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.648960Z'
content_hash: f5b3bcbcb871d557bd9ed4c3d04c9607e5871a2291de84e03a6adf80f976df71
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Lista de recuperadores generados por el usuario de Google <a id="list-of-google-user-triggered-fetchers"></a>


  Los usuarios inician los recuperadores activado por el usuario para ejecutar una función de recuperación en un
  producto de Google. Por ejemplo,
  [Google Site Verifier](https://support.google.com/webmasters/answer/9008080?hl=es-419) actúa a pedido de un usuario, o un sitio alojado en Google Cloud (GCP) tiene una función que permite
  a sus usuarios recuperar una cuenta Feed RSS Debido a que un usuario solicitó la recuperación, estas recuperaciones suelen ignorar las reglas de robots.txt. En general,
  [propiedades técnicas](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers?hl=es-419#crawl-technical-props)
  de los rastreadores de Google también se aplican a los recuperadores activados por el usuario.

  Los rangos de IPs que usan los recuperadores activados por el usuario se publican en los objetos [user-triggered-fetchers.json](https://developers.google.com/static/crawling/ipranges/user-triggered-fetchers.json?hl=es-419), [user-triggered-fetchers-google.json](https://developers.google.com/static/crawling/ipranges/user-triggered-fetchers-google.json?hl=es-419) y [user-triggered-agents.json](https://developers.google.com/static/crawling/ipranges/user-triggered-agents.json?hl=es-419). La máscara de DNS inversa de los recuperadores activados por el usuario, en función de si el recuperador es de Google o del usuario, coincide con `***-***-***-***.gae.googleusercontent.com` o `google-proxy-***-***-***-***.google.com` respectivamente.

  En la siguiente lista, se muestran los buscadores activados por el usuario, sus cadenas de usuario-agente tal como aparecen en
  las solicitudes HTTP y los productos con los que están asociados. La lista no es exhaustiva; solo
  abarca los solicitantes que tienen más probabilidades de aparecer en los archivos de registro y sobre los que
  recibimos preguntas.
## Chrome Web Store <a id="google-cws"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (compatible; Google-CWS)</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["El recuperador de Chrome Web Store solicita las URLs que los desarrolladores proporcionan en los metadatos de sus ext..."]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (compatible; Google-CWS) |
|---|---|
| **Productos asociados** | El recuperador de Chrome Web Store solicita las URLs que los desarrolladores proporcionan en los metadatos de             sus extensiones y temas de Chrome. |


## [Feedfetcher](https://developers.google.com/crawling/docs/crawlers-fetchers/feedfetcher?hl=es-419) <a id="feedfetcher"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>FeedFetcher-Google; (+http://www.google.com/feedfetcher.html)</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["Feedfetcher se usa para rastrear feeds RSS o Atom de Google Noticias y WebSub."]
```

| **Usuario-agente en solicitudes HTTP** | FeedFetcher-Google; (+http://www.google.com/feedfetcher.html) |
|---|---|
| **Productos asociados** | Feedfetcher se usa para rastrear feeds RSS o Atom de Google Noticias y WebSub. |


## Gemini Notebook <a id="gemini-notebook"></a>

```mermaid
block-beta
columns 8
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Agente para dispositivos móviles Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138...</b>"]
  h_2["<b>Agente para dispositivos móviles</b>"]
  h_3["<b>Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (comp...</b>"]
  h_4["<b>Agente para computadoras de escritorio</b>"]
  h_5["<b>Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; G...</b>"]
  h_6["<b>Agente anterior (compatible hasta agosto de 2026)</b>"]
  h_7["<b>`Google-NotebookLM`</b>"]
  c_0_0["Agente para dispositivos móviles"]
  c_0_1["Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (comp..."]
  c_0_2["-"]
  c_0_3["-"]
  c_0_4["-"]
  c_0_5["-"]
  c_0_6["-"]
  c_0_7["-"]
  c_1_0["Agente para computadoras de escritorio"]
  c_1_1["Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; G..."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_1_6["-"]
  c_1_7["-"]
  c_2_0["Agente anterior (compatible hasta agosto de 2026)"]
  c_2_1["`Google-NotebookLM`"]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
  c_2_6["-"]
  c_2_7["-"]
  c_3_0["**Productos asociados**"]
  c_3_1["El recuperador de Gemini Notebook solicita URLs individuales que los usuarios de Gemini Notebook proporcionaron como ..."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
  c_3_6["-"]
  c_3_7["-"]
```

| **Usuario-agente en solicitudes HTTP** | Agente para dispositivos móviles                                    Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook)                                                                Agente para computadoras de escritorio                                    Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook)                                                                Agente anterior (compatible hasta agosto de 2026)                                    `Google-NotebookLM` | Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook) | Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook) | Agente anterior (compatible hasta agosto de 2026) | `Google-NotebookLM` |
|---|---|---|---|---|---|---|---|
| Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook) |  |  |  |  |  |  |
| Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-GeminiNotebook; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-gemininotebook) |  |  |  |  |  |  |
| Agente anterior (compatible hasta agosto de 2026) | `Google-NotebookLM` |  |  |  |  |  |  |
| **Productos asociados** | El recuperador de Gemini Notebook solicita URLs individuales que             los usuarios de [Gemini Notebook](https://notebook.google/?hl=es-419)             proporcionaron como fuentes para sus proyectos. |  |  |  |  |  |  |


## Google-agente <a id="google-agent"></a>

```mermaid
block-beta
columns 6
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Agente para dispositivos móviles Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML,...</b>"]
  h_2["<b>Agente para dispositivos móviles</b>"]
  h_3["<b>Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobil...</b>"]
  h_4["<b>Agente para computadoras de escritorio</b>"]
  h_5["<b>Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers...</b>"]
  c_0_0["Agente para dispositivos móviles"]
  c_0_1["Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobil..."]
  c_0_2["-"]
  c_0_3["-"]
  c_0_4["-"]
  c_0_5["-"]
  c_1_0["Agente para computadoras de escritorio"]
  c_1_1["Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers..."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_2_0["**Productos asociados**"]
  c_2_1["Los agentes alojados en la infraestructura de Google usan Google-Agent para navegar por la Web y realizar acciones cu..."]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
```

| **Usuario-agente en solicitudes HTTP** | Agente para dispositivos móviles                                    Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobile Safari/537.36 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)                                                                Agente para computadoras de escritorio                                    Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) Chrome/W.X.Y.Z Safari/537.36 | Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobile Safari/537.36 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) | Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) Chrome/W.X.Y.Z Safari/537.36 |
|---|---|---|---|---|---|
| Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobile Safari/537.36 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) |  |  |  |  |
| Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) Chrome/W.X.Y.Z Safari/537.36 |  |  |  |  |
| **Productos asociados** | Los agentes alojados en la infraestructura de Google usan Google-Agent para navegar por la Web y             realizar acciones cuando el usuario lo solicita.             Usa rangos de IPs de [user-triggered-agents.json](https://developers.google.com/static/crawling/ipranges/user-triggered-agents.json?hl=es-419). |  |  |  |  |


## Mensajes de Google <a id="google-messages"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>GoogleMessages</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["El recuperador de Mensajes de Google se usa para generar vistas previas de los vínculos de las URLs que se envían en ..."]
```

| **Usuario-agente en solicitudes HTTP** | GoogleMessages |
|---|---|
| **Productos asociados** | El recuperador de Mensajes de Google se usa para generar vistas previas de los vínculos de las URLs que se envían en los mensajes de chat. |


## Google Pinpoint <a id="google-pinpoint"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Google-Pinpoint</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["El recuperador `Google-Pinpoint` solicita URLs individuales que los usuarios de Pinpoint especificaron como fuentes p..."]
```

| **Usuario-agente en solicitudes HTTP** | Google-Pinpoint |
|---|---|
| **Productos asociados** | El recuperador `Google-Pinpoint` solicita URLs individuales que los usuarios de             [Pinpoint](https://support.google.com/pinpoint/answer/11948320?hl=es-419)             especificaron como fuentes para sus colecciones personales de documentos. |


## Publisher Center de Google <a id="googleproducer"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>GoogleProducer; (+https://developers.google.com/search/docs/crawling-indexing/google-producer)</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["Recuperaciones y procesos de Publisher Center de Google que los publicadores proporcionaron de forma explícita para u..."]
```

| **Usuario-agente en solicitudes HTTP** | GoogleProducer; (+https://developers.google.com/search/docs/crawling-indexing/google-producer) |
|---|---|
| **Productos asociados** | Recuperaciones y procesos de Publisher Center de Google             [que los publicadores proporcionaron de forma explícita](https://support.google.com/news/publisher-center/answer/9545414?hl=es-419)             para usarlos en las páginas de destino de Google Noticias. |


## [Lectura en voz alta de Google](https://developers.google.com/crawling/docs/crawlers-fetchers/read-aloud-user-agent?hl=es-419) <a id="google-read-aloud"></a>

```mermaid
block-beta
columns 8
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Agente para dispositivos móviles Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138...</b>"]
  h_2["<b>Agente para dispositivos móviles</b>"]
  h_3["<b>Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (comp...</b>"]
  h_4["<b>Agente para computadoras de escritorio</b>"]
  h_5["<b>Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; G...</b>"]
  h_6["<b>Agente anterior (obsoleto)</b>"]
  h_7["<b>`google-speakr`</b>"]
  c_0_0["Agente para dispositivos móviles"]
  c_0_1["Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (comp..."]
  c_0_2["-"]
  c_0_3["-"]
  c_0_4["-"]
  c_0_5["-"]
  c_0_6["-"]
  c_0_7["-"]
  c_1_0["Agente para computadoras de escritorio"]
  c_1_1["Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; G..."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_1_6["-"]
  c_1_7["-"]
  c_2_0["Agente anterior (obsoleto)"]
  c_2_1["`google-speakr`"]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
  c_2_6["-"]
  c_2_7["-"]
  c_3_0["**Productos asociados**"]
  c_3_1["A pedido del usuario, Google Read Aloud recupera y lee páginas web con la función de texto a voz (TTS)."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
  c_3_6["-"]
  c_3_7["-"]
```

| **Usuario-agente en solicitudes HTTP** | Agente para dispositivos móviles                                    Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943)                                                                Agente para computadoras de escritorio                                    Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943)                                                                Agente anterior (obsoleto)                                    `google-speakr` | Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943) | Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943) | Agente anterior (obsoleto) | `google-speakr` |
|---|---|---|---|---|---|---|---|
| Agente para dispositivos móviles | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943) |  |  |  |  |  |  |
| Agente para computadoras de escritorio | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943) |  |  |  |  |  |  |
| Agente anterior (obsoleto) | `google-speakr` |  |  |  |  |  |  |
| **Productos asociados** | A pedido del usuario, Google Read Aloud [recupera y lee páginas web con la función de texto a voz (TTS)](https://developers.google.com/crawling/docs/crawlers-fetchers/read-aloud-user-agent?hl=es-419). |  |  |  |  |  |  |


## [Google Site Verifier](https://support.google.com/webmasters/answer/9008080?hl=es-419) <a id="google_site_verifier"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (compatible; Google-Site-Verification/1.0)</b>"]
  c_0_0["**Productos asociados**"]
  c_0_1["Google Site Verifier recupera los tokens de verificación de Search Console."]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (compatible; Google-Site-Verification/1.0) |
|---|---|
| **Productos asociados** | Google Site Verifier recupera los tokens de verificación de Search Console. |
