---
title: Cuadrículas de tarjetas | Starlight
source_url: https://starlight.astro.build/es/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:16.704848Z'
content_hash: 50be84b85469ab1b7b53d9754b7769db6f196f5a665969f8e5f09214aac381ea
breadcrumbs: []
parent: null
order: 89
license: null
---

# Cuadrículas de tarjetas <a id="_top"></a>

Para envolver múltiples componentes [`<Card>`](/es/components/cards/) o [`<LinkCard>`](/es/components/link-cards/) en una cuadrícula, usa el componente `<CardGrid>`.
*Preview*

Estrellas
Sirius, Vega, Betelgeuse
Lunas
Io, Europa, Ganymede
## Importación <a id="importación"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

### Agrupar tarjetas <a id="agrupar-tarjetas"></a>

Muestra varios componentes [`<Card>`](/es/components/cards/) uno al lado del otro cuando hay suficiente espacio agrupándolos con el componente `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="Revisa esto" icon="open-book">    Contenido interesante que deseas destacar.  </Card>  <Card title="Otra caracaterística" icon="information">    Más información que deseas compartir.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="Revisa esto" icon="open-book" %}Contenido interesante que deseas destacar.{% /card %}
{% card title="Otra caracaterística" icon="information" %}Más información que deseas compartir.{% /card %}{% /cardgrid %}
```
*Preview*

Revisa esto
Contenido interesante que deseas destacar.
Otra caracaterística
Más información que deseas compartir.
### Agrupar tarjetas de enlace <a id="agrupar-tarjetas-de-enlace"></a>

Muestra varios componentes [`<LinkCard>`](/es/components/link-cards/) uno al lado del otro cuando hay suficiente espacio agrupándolos con el componente `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard    title="Creación de contenido en Markdown"    href="/es/guides/authoring-content/"  />  <LinkCard title="Componentes" href="/es/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Creación de contenido en Markdown" href="/es/guides/authoring-content/" /%}
{% linkcard title="Componentes" href="/es/components/using-components/" /%}{% /cardgrid %}
```
*Preview*
[Creación de contenido en Markdown](/es/guides/authoring-content/)
[Componentes](/es/components/using-components/)

### Tarjetas escalonadas <a id="tarjetas-escalonadas"></a>

Cambia la segunda columna de la cuadrícula verticalmente para agregar interés visual agregando el atributo [`stagger`](#stagger) al componente `<CardGrid>`.
Este atributo es útil en tu página de inicio para mostrar las características clave de tu proyecto.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="Revisa esto" icon="open-book">    Contenido interesante que deseas destacar.  </Card>  <Card title="Otra característica" icon="information">    Más información que deseas compartir.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="Revisa esto" icon="open-book" %}Contenido interesante que deseas destacar.{% /card %}
{% card title="Otra característica" icon="information" %}Más información que deseas compartir.{% /card %}{% /cardgrid %}
```
*Preview*

Revisa esto
Contenido interesante que deseas destacar.
Otra característica
Más información que deseas compartir.
## Props de `<CardGrid>` <a id="props-de-cardgrid"></a>

**Implementación:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
El componente `<CardGrid>` acepta las siguientes propiedades:
### `stagger` <a id="stagger"></a>

**tipo:** `boolean`
Define si se deben escalonar las tarjetas en la cuadrícula o no.