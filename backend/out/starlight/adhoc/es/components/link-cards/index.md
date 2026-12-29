---
title: Tarjetas de enlace | Starlight
source_url: https://starlight.astro.build/es/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:40.114255Z'
content_hash: ee47209f85bea62fac9620b891f40a0ac896226b37f7f72c60854e3328ec43e9
breadcrumbs: []
parent: null
order: 95
license: null
---

# Tarjetas de enlace <a id="_top"></a>

Para mostrar enlaces a diferentes páginas de forma destacada, utiliza el componente `<LinkCard>`.
*Preview*
[Personalización de Starlight](/es/guides/customization/)Aprende a personalizar tu sitio de Starlight con estilos personalizados, fuentes y más.

## Importación <a id="importación"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Mostrar un enlace de forma destacada utilizando el componente `<LinkCard>`.
Cada `<LinkCard>` requiere un atributo [`title`](#title) y un atributo [`href`](#href).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Creación de contenido en Markdown"  href="/es/guides/authoring-content/"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Creación de contenido en Markdown" href="/es/guides/authoring-content/" /%}
```
*Preview*
[Creación de contenido en Markdown](/es/guides/authoring-content/)

### Agregar una descripción de enlace <a id="agregar-una-descripción-de-enlace"></a>

Agrega una descripción breve a una tarjeta de enlace utilizando el atributo [`description`](#description).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Internacionalización"  href="/es/guides/i18n/"  description="Configura Starlight para admitir varios idiomas."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Internacionalización"   href="/es/guides/i18n/"   description="Configura Starlight para admitir varios idiomas." /%}
```
*Preview*
[Internacionalización](/es/guides/i18n/)Configura Starlight para admitir varios idiomas.

### Agrupar tarjetas de enlace <a id="agrupar-tarjetas-de-enlace"></a>

Muestra varias tarjetas de enlace una al lado de la otra cuando hay suficiente espacio agrupándolas con el componente [`<CardGrid>`](/es/components/card-grids/).
Ve la guía [“Agrupar tarjetas de enlace”](/es/components/card-grids/#agrupar-tarjetas) para un ejemplo.
## Props de `<LinkCard>` <a id="props-de-linkcard"></a>

**Implementación:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
El componente `<LinkCard>` acepta las siguientes propiedades, así como todos los demás atributos de los elementos [`<a>`](https://developer.mozilla.org/es/docs/Web/HTML/Element/a):
### `title` <a id="title"></a>

**requerido**  

**tipo:** `string`
El título de la tarjeta de enlace a mostrar.
### `href` <a id="href"></a>

**requerido**  

**tipo:** `string`
El URL al que enlazar cuando se interactúa con la tarjeta.
### `description` <a id="description"></a>

**tipo:** `string`
Una descripción opcional para mostrar debajo del título.