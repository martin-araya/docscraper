---
title: Lista de rastreadores para casos específicos de Google
source_url: https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.648530Z'
content_hash: e7afae28fa097bfc38ab9eeef62c5d2740831156c5e223fa198eaf7df1f974a2
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Lista de rastreadores para casos específicos de Google <a id="list-of-googles-special-case-crawlers"></a>


  Cuando existe un acuerdo entre el sitio rastreado y el producto sobre el proceso de rastreo, se usan los rastreadores para casos específicos. Por ejemplo, `AdsBot` ignora el usuario-agente global de robots.txt (`*`) con el permiso del publicador del anuncio. En general,
  [propiedades técnicas](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers?hl=es-419#crawl-technical-props)
  de los rastreadores de Google también se aplican a los rastreadores para casos específicos.

  Los rastreadores de casos específicos pueden ignorar las reglas de robots.txt y, por lo tanto, operan desde un rango de IP diferente al de los rastreadores comunes. Los rangos de IP se publican en el objeto [special-Crawlers.json](https://developers.google.com/static/crawling/ipranges/special-crawlers.json?hl=es-419). La máscara de DNS inversa de los rastreadores para casos específicos coincide con `rate-limited-proxy-***-***-***-***.google.com`.

  En la siguiente lista, se muestran los rastreadores para casos específicos, sus cadenas de usuario-agente tal como aparecen en las solicitudes HTTP, sus tokens de usuario-agente para la línea `User-agent:` en robots.txt y los productos que se ven afectados por las preferencias de rastreo del rastreador. La lista no
  es exhaustiva; solo abarca los solicitantes que tienen más probabilidades de aparecer en los archivos de registro y
  sobre los que recibimos preguntas.
## [APIs-Google](https://developers.google.com/crawling/docs/crawlers-fetchers/apis-user-agent?hl=es-419) <a id="apis-google"></a>

```mermaid
block-beta
columns 6
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>APIs-Google (+https://developers.google.com/webmasters/APIs-Google.html)</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  h_4["<b>-</b>"]
  h_5["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `APIs-Google` Se ignora el usuario-agente global (`*`). Ejemplo de grupo de rob..."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`APIs-Google` Se ignora el usuario-agente global (`*`)."]
  c_0_4["Ejemplo de grupo de robots.txt"]
  c_0_5["user-agent: **APIs-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`APIs-Google` Se ignora el usuario-agente global (`*`)."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_2_0["Ejemplo de grupo de robots.txt"]
  c_2_1["user-agent: **APIs-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
  c_3_0["**Productos afectados**"]
  c_3_1["Las preferencias de rastreo dirigidas al usuario-agente `APIs-Google` afectan la entrega de mensajes de notificación ..."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
```

| **Usuario-agente en solicitudes HTTP** | APIs-Google (+https://developers.google.com/webmasters/APIs-Google.html) |  |  |  |  |
|---|---|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                    `APIs-Google`                                      Se ignora el usuario-agente global (`*`).                                                                Ejemplo de grupo de robots.txt                                    user-agent: **APIs-Google** allow: /archive/1Q84 disallow: /archive/ | Token de usuario-agente en robots.txt | `APIs-Google`                                      Se ignora el usuario-agente global (`*`). | Ejemplo de grupo de robots.txt | user-agent: **APIs-Google** allow: /archive/1Q84 disallow: /archive/ |
| Token de usuario-agente en robots.txt | `APIs-Google`                                      Se ignora el usuario-agente global (`*`). |  |  |  |  |
| Ejemplo de grupo de robots.txt | user-agent: **APIs-Google** allow: /archive/1Q84 disallow: /archive/ |  |  |  |  |
| **Productos afectados** | Las preferencias de rastreo dirigidas al usuario-agente `APIs-Google` afectan la             entrega de mensajes de notificación push por parte de las APIs de Google. |  |  |  |  |


## AdsBot para Web móvil <a id="adsbot-mobile-web"></a>

```mermaid
block-beta
columns 6
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/*W.X.Y.Z* Mob...</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  h_4["<b>-</b>"]
  h_5["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`). Ejemplo de gru..."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`)."]
  c_0_4["Ejemplo de grupo de robots.txt"]
  c_0_5["user-agent: **AdsBot-Google-Mobile** allow: /archive/1Q84 disallow: /archive/"]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`)."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_2_0["Ejemplo de grupo de robots.txt"]
  c_2_1["user-agent: **AdsBot-Google-Mobile** allow: /archive/1Q84 disallow: /archive/"]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
  c_3_0["**Productos afectados**"]
  c_3_1["Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile` afectan la capacidad de Google Ads par..."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) [Chrome/*W.X.Y.Z*](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers?hl=es-419#user_agent_version) Mobile Safari/537.36 (compatible; AdsBot-Google-Mobile; +http://www.google.com/mobile/adsbot.html) |  |  |  |  |
|---|---|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                    `AdsBot-Google-Mobile`                                      Se ignora el usuario-agente global (`*`).                                                                Ejemplo de grupo de robots.txt                                    user-agent: **AdsBot-Google-Mobile** allow: /archive/1Q84 disallow: /archive/ | Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile`                                      Se ignora el usuario-agente global (`*`). | Ejemplo de grupo de robots.txt | user-agent: **AdsBot-Google-Mobile** allow: /archive/1Q84 disallow: /archive/ |
| Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile`                                      Se ignora el usuario-agente global (`*`). |  |  |  |  |
| Ejemplo de grupo de robots.txt | user-agent: **AdsBot-Google-Mobile** allow: /archive/1Q84 disallow: /archive/ |  |  |  |  |
| **Productos afectados** | Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile`             afectan la capacidad de Google Ads para verificar la             [calidad de los anuncios de las páginas web](https://support.google.com/google-ads/answer/2404197?hl=es-419). |  |  |  |  |


## AdsBot <a id="adsbot"></a>

```mermaid
block-beta
columns 6
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>AdsBot-Google (+http://www.google.com/adsbot.html)</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  h_4["<b>-</b>"]
  h_5["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `AdsBot-Google` Se ignora el usuario-agente global (`*`). Ejemplo de grupo de r..."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`AdsBot-Google` Se ignora el usuario-agente global (`*`)."]
  c_0_4["Ejemplo de grupo de robots.txt"]
  c_0_5["user-agent: **AdsBot-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`AdsBot-Google` Se ignora el usuario-agente global (`*`)."]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_2_0["Ejemplo de grupo de robots.txt"]
  c_2_1["user-agent: **AdsBot-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_2_2["-"]
  c_2_3["-"]
  c_2_4["-"]
  c_2_5["-"]
  c_3_0["**Productos afectados**"]
  c_3_1["Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google` afectan la capacidad de Google Ads para verif..."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
```

| **Usuario-agente en solicitudes HTTP** | AdsBot-Google (+http://www.google.com/adsbot.html) |  |  |  |  |
|---|---|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                    `AdsBot-Google`                                      Se ignora el usuario-agente global (`*`).                                                                Ejemplo de grupo de robots.txt                                    user-agent: **AdsBot-Google** allow: /archive/1Q84 disallow: /archive/ | Token de usuario-agente en robots.txt | `AdsBot-Google`                                      Se ignora el usuario-agente global (`*`). | Ejemplo de grupo de robots.txt | user-agent: **AdsBot-Google** allow: /archive/1Q84 disallow: /archive/ |
| Token de usuario-agente en robots.txt | `AdsBot-Google`                                      Se ignora el usuario-agente global (`*`). |  |  |  |  |
| Ejemplo de grupo de robots.txt | user-agent: **AdsBot-Google** allow: /archive/1Q84 disallow: /archive/ |  |  |  |  |
| **Productos afectados** | Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google` afectan             la capacidad de Google Ads para verificar             [la calidad de los anuncios de las páginas web](https://support.google.com/google-ads/answer/2404197?hl=es-419). |  |  |  |  |


## Google-Safety <a id="google-safety"></a>

```mermaid
block-beta
columns 2
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Google-Safety</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["El usuario-agente de Google-Safety ignora las reglas de robots.txt."]
  c_1_0["**Productos afectados**"]
  c_1_1["El usuario-agente de Google-Safety controla el rastreo específico por abuso, como el descubrimiento de software malic..."]
```

| **Usuario-agente en solicitudes HTTP** | Google-Safety |
|---|---|
| **robots.txt** | El usuario-agente de Google-Safety ignora las reglas de robots.txt. |
| **Productos afectados** | El usuario-agente de Google-Safety controla el rastreo específico por abuso, como el descubrimiento de software malicioso para los vínculos públicos en las propiedades de Google. Por lo tanto, no se ve afectado por las preferencias de rastreo. |


## `Mediapartners-Google` <a id="mediapartners-google"></a>

```mermaid
block-beta
columns 6
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Agente para computadoras de escritorio Mediapartners-Google Agente para dispositivos móviles *(Various mobile device ...</b>"]
  h_2["<b>Agente para computadoras de escritorio</b>"]
  h_3["<b>Mediapartners-Google</b>"]
  h_4["<b>Agente para dispositivos móviles</b>"]
  h_5["<b>*(Various mobile device types)* (compatible; Mediapartners-Google/2.1; +http://www.google.com/bot.html)</b>"]
  c_0_0["Agente para computadoras de escritorio"]
  c_0_1["Mediapartners-Google"]
  c_0_2["-"]
  c_0_3["-"]
  c_0_4["-"]
  c_0_5["-"]
  c_1_0["Agente para dispositivos móviles"]
  c_1_1["*(Various mobile device types)* (compatible; Mediapartners-Google/2.1; +http://www.google.com/bot.html)"]
  c_1_2["-"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["-"]
  c_2_0["**robots.txt**"]
  c_2_1["Token de usuario-agente en robots.txt `Mediapartners-Google` Se ignora el usuario-agente global (`*`). Ejemplo de gru..."]
  c_2_2["Token de usuario-agente en robots.txt"]
  c_2_3["`Mediapartners-Google` Se ignora el usuario-agente global (`*`)."]
  c_2_4["Ejemplo de grupo de robots.txt"]
  c_2_5["user-agent: **Mediapartners-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_3_0["Token de usuario-agente en robots.txt"]
  c_3_1["`Mediapartners-Google` Se ignora el usuario-agente global (`*`)."]
  c_3_2["-"]
  c_3_3["-"]
  c_3_4["-"]
  c_3_5["-"]
  c_4_0["Ejemplo de grupo de robots.txt"]
  c_4_1["user-agent: **Mediapartners-Google** allow: /archive/1Q84 disallow: /archive/"]
  c_4_2["-"]
  c_4_3["-"]
  c_4_4["-"]
  c_4_5["-"]
  c_5_0["**Productos afectados**"]
  c_5_1["El rastreador de `Mediapartners-Google` visita los sitios participantes para proporcionarles anuncios relevantes. Las..."]
  c_5_2["-"]
  c_5_3["-"]
  c_5_4["-"]
  c_5_5["-"]
```

| **Usuario-agente en solicitudes HTTP** | Agente para computadoras de escritorio                                    Mediapartners-Google                                                                Agente para dispositivos móviles                                    *(Various mobile device types)* (compatible; Mediapartners-Google/2.1; +http://www.google.com/bot.html) | Agente para computadoras de escritorio | Mediapartners-Google | Agente para dispositivos móviles | *(Various mobile device types)* (compatible; Mediapartners-Google/2.1; +http://www.google.com/bot.html) |
|---|---|---|---|---|---|
| Agente para computadoras de escritorio | Mediapartners-Google |  |  |  |  |
| Agente para dispositivos móviles | *(Various mobile device types)* (compatible; Mediapartners-Google/2.1; +http://www.google.com/bot.html) |  |  |  |  |
| **robots.txt** | Token de usuario-agente en robots.txt                                    `Mediapartners-Google`                                      Se ignora el usuario-agente global (`*`).                                                                Ejemplo de grupo de robots.txt                                    user-agent: **Mediapartners-Google** allow: /archive/1Q84 disallow: /archive/ | Token de usuario-agente en robots.txt | `Mediapartners-Google`                                      Se ignora el usuario-agente global (`*`). | Ejemplo de grupo de robots.txt | user-agent: **Mediapartners-Google** allow: /archive/1Q84 disallow: /archive/ |
| Token de usuario-agente en robots.txt | `Mediapartners-Google`                                      Se ignora el usuario-agente global (`*`). |  |  |  |  |
| Ejemplo de grupo de robots.txt | user-agent: **Mediapartners-Google** allow: /archive/1Q84 disallow: /archive/ |  |  |  |  |
| **Productos afectados** | El rastreador de `Mediapartners-Google` visita los sitios participantes para             proporcionarles anuncios relevantes. Las preferencias de rastreo dirigidas al usuario-agente `Mediapartners-Google`             afectan a varios productos de Google relacionados con los anuncios (por ejemplo,             [Google AdSense](https://support.google.com/adsense/answer/99376?hl=es-419) y             [Google Ad Manager](https://support.google.com/admanager/answer/6023726?hl=es-419)). |  |  |  |  |


## Rastreadores para casos específicos dados de baja <a id="retired-special-case-crawlers"></a>


    Los siguientes rastreadores para casos específicos ya no están en uso y solo se indican aquí como referencia histórica.
### AdsBot para Web móvil <a id="adsbot-mobile-web_1"></a>

```mermaid
block-beta
columns 4
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (iPhone; CPU iPhone OS 14\_7\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mo...</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`)."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`)."]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`AdsBot-Google-Mobile` Se ignora el usuario-agente global (`*`)."]
  c_1_2["-"]
  c_1_3["-"]
  c_2_0["**Productos afectados**"]
  c_2_1["Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile` afectaron la capacidad de Google Ads p..."]
  c_2_2["-"]
  c_2_3["-"]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (iPhone; CPU iPhone OS 14\_7\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mobile/15E148 Safari/604.1 (compatible; AdsBot-Google-Mobile; +http://www.google.com/mobile/adsbot.html) |  |  |
|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                        `AdsBot-Google-Mobile`                                          Se ignora el usuario-agente global (`*`). | Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile`                                          Se ignora el usuario-agente global (`*`). |
| Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile`                                          Se ignora el usuario-agente global (`*`). |  |  |
| **Productos afectados** | Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile`               afectaron la capacidad de Google Ads para verificar la [calidad de los anuncios de las páginas web](https://support.google.com/google-ads/answer/2404197?hl=es-419) en dispositivos iPhone. |  |  |


### Duplex en la Web <a id="duplex"></a>

```mermaid
block-beta
columns 4
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (Linux; Android 11; Pixel 2; DuplexWeb-Google/1.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.424...</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `DuplexWeb-Google` Duplex en la Web puede ignorar el comodín `*`."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`DuplexWeb-Google` Duplex en la Web puede ignorar el comodín `*`."]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`DuplexWeb-Google` Duplex en la Web puede ignorar el comodín `*`."]
  c_1_2["-"]
  c_1_3["-"]
  c_2_0["**Productos afectados**"]
  c_2_1["Admitía el servicio web de Duplex en la Web."]
  c_2_2["-"]
  c_2_3["-"]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (Linux; Android 11; Pixel 2; DuplexWeb-Google/1.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.193 Mobile Safari/537.36 |  |  |
|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                        `DuplexWeb-Google`                                          Duplex en la Web puede ignorar el comodín `*`. | Token de usuario-agente en robots.txt | `DuplexWeb-Google`                                          Duplex en la Web puede ignorar el comodín `*`. |
| Token de usuario-agente en robots.txt | `DuplexWeb-Google`                                          Duplex en la Web puede ignorar el comodín `*`. |  |  |
| **Productos afectados** | Admitía el servicio web de Duplex en la Web. |  |  |


### [Google Favicon](https://developers.google.com/search/docs/appearance/favicon-in-search?hl=es-419#crawler) <a id="google-favicon"></a>

```mermaid
block-beta
columns 4
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/49.0.2623.75 Safari/537.36 Google Favicon</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `Googlebot-Image` `Googlebot`"]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`Googlebot-Image` `Googlebot`"]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`Googlebot-Image` `Googlebot`"]
  c_1_2["-"]
  c_1_3["-"]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/49.0.2623.75 Safari/537.36 Google Favicon |  |  |
|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                        `Googlebot-Image`                                          `Googlebot` | Token de usuario-agente en robots.txt | `Googlebot-Image`                                          `Googlebot` |
| Token de usuario-agente en robots.txt | `Googlebot-Image`                                          `Googlebot` |  |  |


### Apps móviles para Android <a id="mobile-apps-android"></a>

```mermaid
block-beta
columns 4
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>AdsBot-Google-Mobile-Apps</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `AdsBot-Google-Mobile-Apps` El usuario-agente `AdsBot-Google-Mobile-Apps` obede..."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`AdsBot-Google-Mobile-Apps` El usuario-agente `AdsBot-Google-Mobile-Apps` obedeció las reglas de robots `AdsBot-Googl..."]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`AdsBot-Google-Mobile-Apps` El usuario-agente `AdsBot-Google-Mobile-Apps` obedeció las reglas de robots `AdsBot-Googl..."]
  c_1_2["-"]
  c_1_3["-"]
  c_2_0["**Productos afectados**"]
  c_2_1["Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile-Apps` afectan la capacidad de Google Ad..."]
  c_2_2["-"]
  c_2_3["-"]
```

| **Usuario-agente en solicitudes HTTP** | AdsBot-Google-Mobile-Apps |  |  |
|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                        `AdsBot-Google-Mobile-Apps`                                          El usuario-agente `AdsBot-Google-Mobile-Apps` obedeció las reglas de robots [`AdsBot-Google`](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=es-419#adsbot), pero ignoró el usuario-agente global (`*`). | Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile-Apps`                                          El usuario-agente `AdsBot-Google-Mobile-Apps` obedeció las reglas de robots [`AdsBot-Google`](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=es-419#adsbot), pero ignoró el usuario-agente global (`*`). |
| Token de usuario-agente en robots.txt | `AdsBot-Google-Mobile-Apps`                                          El usuario-agente `AdsBot-Google-Mobile-Apps` obedeció las reglas de robots [`AdsBot-Google`](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=es-419#adsbot), pero ignoró el usuario-agente global (`*`). |  |  |
| **Productos afectados** | Las preferencias de rastreo dirigidas al usuario-agente `AdsBot-Google-Mobile-Apps`               afectan la capacidad de Google Ads para verificar la [calidad de los anuncios](https://support.google.com/google-ads/answer/2404197?hl=es-419)             en las páginas de apps para Android. |  |  |


### Web Light <a id="weblight"></a>

```mermaid
block-beta
columns 4
  h_0["<b>**Usuario-agente en solicitudes HTTP**</b>"]
  h_1["<b>Mozilla/5.0 (Linux; Android 4.2.1; en-us; Nexus 5 Build/JOP40D) AppleWebKit/535.19 (KHTML, like Gecko; googleweblight...</b>"]
  h_2["<b>-</b>"]
  h_3["<b>-</b>"]
  c_0_0["**robots.txt**"]
  c_0_1["Token de usuario-agente en robots.txt `googleweblight` El usuario-agente de `googleweblight` solo se usaba para las s..."]
  c_0_2["Token de usuario-agente en robots.txt"]
  c_0_3["`googleweblight` El usuario-agente de `googleweblight` solo se usaba para las solicitudes explícitas de navegación de..."]
  c_1_0["Token de usuario-agente en robots.txt"]
  c_1_1["`googleweblight` El usuario-agente de `googleweblight` solo se usaba para las solicitudes explícitas de navegación de..."]
  c_1_2["-"]
  c_1_3["-"]
  c_2_0["**Productos afectados**"]
  c_2_1["El usuario-agente de Web Light verificaba la presencia del encabezado `no-transform` cada vez que un usuario hacía cl..."]
  c_2_2["-"]
  c_2_3["-"]
```

| **Usuario-agente en solicitudes HTTP** | Mozilla/5.0 (Linux; Android 4.2.1; en-us; Nexus 5 Build/JOP40D) AppleWebKit/535.19 (KHTML, like Gecko; googleweblight) Chrome/38.0.1025.166 Mobile Safari/535.19 |  |  |
|---|---|---|---|
| **robots.txt** | Token de usuario-agente en robots.txt                                        `googleweblight`                                          El usuario-agente de `googleweblight` solo se usaba para las solicitudes explícitas de navegación de un visitante humano, por lo que podía ignorar las reglas de robots.txt, cuyo fin es bloquear las solicitudes de rastreo automáticas. | Token de usuario-agente en robots.txt | `googleweblight`                                          El usuario-agente de `googleweblight` solo se usaba para las solicitudes explícitas de navegación de un visitante humano, por lo que podía ignorar las reglas de robots.txt, cuyo fin es bloquear las solicitudes de rastreo automáticas. |
| Token de usuario-agente en robots.txt | `googleweblight`                                          El usuario-agente de `googleweblight` solo se usaba para las solicitudes explícitas de navegación de un visitante humano, por lo que podía ignorar las reglas de robots.txt, cuyo fin es bloquear las solicitudes de rastreo automáticas. |  |  |
| **Productos afectados** | El usuario-agente de Web Light verificaba la presencia del encabezado `no-transform` cada vez que un usuario hacía clic en tu página en la Búsqueda bajo las condiciones adecuadas. |  |  |
