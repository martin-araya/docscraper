---
title: Documentación ecológica | Starlight
source_url: https://starlight.astro.build/es/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:31.217422Z'
content_hash: ea00791fefce0b115b4ec45432da1b9adc2294733c03a341aa6c4ae1a49e251d
breadcrumbs: []
parent: null
order: 99
license: null
---

# Documentación ecológica <a id="_top"></a>

Las estimaciones del impacto climático de la industria web oscilan entre el [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) y el [4% de las emisiones globales de carbono](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), equivalente aproximadamente a las emisiones de la industria de la aviación.
Hay muchos factores complejos en el cálculo del impacto ecológico de un sitio web, pero esta guía incluye algunos consejos para reducir la huella ambiental de tu sitio de documentación.
La buena noticia es que elegir Starlight es un excelente comienzo.
Según el Website Carbon Calculator, este sitio es [más limpio que el 98% de las páginas web analizadas](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), produciendo 0.01g de CO₂ por visita a la página.
## Peso de la página <a id="peso-de-la-página"></a>

Cuanto más datos transfiera una página web, más recursos energéticos requerirá.
En abril de 2023, la mediana de una página web requería que un usuario descargara más de 2.000 KB, según [los datos del HTTP Archive](https://httparchive.org/reports/state-of-the-web).
Starlight construye páginas que son lo más livianas posible.
Por ejemplo, en una primera visita, un usuario descargará menos de 50 KB de datos comprimidos, lo que representa solo el 2.5% de la mediana del archivo HTTP.
Con una buena estrategia de almacenamiento en caché, las navegaciones posteriores pueden descargar tan solo 10 KB.
### Imágenes <a id="imágenes"></a>

Si bien Starlight proporciona una buena base, las imágenes que agregas a tus páginas de documentación pueden aumentar rápidamente el peso de la página.
Starlight utiliza el [soporte de assets optimizados](https://docs.astro.build/es/guides/images/) de Astro para optimizar las imágenes locales en tus archivos Markdown y MDX.
### Componentes UI <a id="componentes-ui"></a>

Los componentes construidos con frameworks UI como React o Vue pueden añadir fácilmente grandes cantidades de JavaScript a una página.
Sin embargo, debido a que Starlight está construido sobre Astro, los componentes como estos no cargan **ningún JavaScript del lado del cliente de forma predeterminada**, gracias a las [islas de Astro](https://docs.astro.build/es/concepts/islands/).
### Caché <a id="caché"></a>

La caché se utiliza para controlar cuánto tiempo un navegador almacena y reutiliza los datos que ya ha descargado.
Una buena estrategia de caché asegura que un usuario obtenga nuevo contenido tan pronto como sea posible cuando cambia, pero también evita descargar innecesariamente el mismo contenido una y otra vez cuando no ha cambiado.
La forma más común de configurar la caché es mediante la [cabecera HTTP `Cache-Control`](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Al utilizar Starlight, puedes establecer un tiempo de caché prolongado para todo lo que se encuentra en el directorio `/_astro/`.
Este directorio contiene CSS, JavaScript y otros recursos empaquetados que se pueden almacenar en caché de forma segura para siempre, reduciendo las descargas innecesarias:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Cómo configurar la caché depende de tu proveedor de alojamiento web. Por ejemplo, Vercel aplica automáticamente esta estrategia de caché sin necesidad de configuración, mientras que en Netlify puedes establecer [cabeceras personalizadas](https://docs.netlify.com/routing/headers/) añadiendo un archivo `public/_headers` a tu proyecto:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Consumo de energía <a id="consumo-de-energía"></a>

La forma en que se construye una página web puede afectar la cantidad de energía necesaria para que funcione en el dispositivo de un usuario.
Al utilizar un JavaScript mínimo, Starlight reduce la cantidad de potencia de procesamiento que necesita el teléfono, la tableta o la computadora de un usuario para cargar y renderizar las páginas.
Ten en cuenta que al agregar funciones como scripts de seguimiento de análisis o contenido pesado en JavaScript como incrustaciones de video, esto puede aumentar el consumo de energía de la página.
Si necesitas analíticas, considera elegir una opción liviana como [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) o [Plausible](https://plausible.io/).
Las incrustaciones de videos de servicios como YouTube y Vimeo se pueden mejorar al [cargar el video cuando haya interacción del usuario](https://web.dev/iframe-lazy-loading/).
Paquetes como [`astro-embed`](https://www.npmjs.com/package/astro-embed) pueden ser útiles para servicios comunes.
## Hospedaje <a id="hospedaje"></a>

El lugar donde se hospeda una página web puede tener un gran impacto en la ecología de tu sitio de documentación.
Los centros de datos y las granjas de servidores pueden tener un alto consumo de electricidad y un uso intensivo del agua.
Elegir un proveedor de alojamiento que utilice energía renovable significa tener emisiones de carbono más bajas para tu sitio. El [Directorio de la Web Ecológica](https://www.thegreenwebfoundation.org/directory/) es una herramienta que puede ayudarte a encontrar empresas de alojamiento.
## Comparaciones <a id="comparaciones"></a>

¿Curioso por saber cómo se comparan otros frameworks de documentación?
Estas pruebas con el [Website Carbon Calculator](https://www.websitecarbon.com/) comparan páginas similares construidas con diferentes herramientas.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ por visita a la página</b>"]
  h_2["<b>Calificación</b>"]
  c_0_0["Starlight"]
  c_0_1["0,01g"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0,04g"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0,04g"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0,04g"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0,04g"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0,05g"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0,05g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0,08g"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0,09g"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0,09g"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0,10g"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0,11g"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0,44g"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0,73g"]
  c_13_2["F"]
```

| Framework | CO₂ por visita a la página | Calificación |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0,01g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0,04g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0,04g | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0,04g | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0,04g | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0,05g | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0,05g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0,08g | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0,09g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0,09g | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0,10g | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0,11g | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0,44g | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0,73g | F |


Datos recopilados el 21 de abril de 2026. Haz clic en un enlace para ver cifras actualizadas.
## Más recursos <a id="más-recursos"></a>

### Herramientas <a id="herramientas"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [Control de Carbono WebPageTest](https://www.webpagetest.org/carbon-control/)

### Artículos y charlas <a id="artículos-y-charlas"></a>

- [“Construyendo una web más ecológica”](https://youtu.be/EfPoOt7T5lg), charla de Michelle Barker
- [“Estrategias de desarrollo web sostenible dentro de una organización”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), artículo de Michelle Barker
- [“Una web sostenible para todos”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), charla de Tom Greenwood
- [“Cómo el contenido web puede afectar el consumo de energía”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), artículo de Benjamin Poulain y Simon Fraser