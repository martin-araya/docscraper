---
title: Apartados | Starlight
source_url: https://starlight.astro.build/es/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:08.173178Z'
content_hash: 11fb4063f5cf9712d41612d3465ad5fa09e74d2612db07b228ca9b9856289664
breadcrumbs: []
parent: null
order: 87
license: null
---

# Apartados <a id="_top"></a>

Para mostrar información secundaria junto al contenido principal de una página, usa el componente `<Aside>`.
*Preview*

## Importación <a id="importación"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra un apartado (también conocido como “admoniciones” o “llamadas”) usando el componente `<Aside>`.
Un `<Aside>` también puede tener un atributo opcional [`type`](#type), que controla el color, el icono y el título predeterminado del apartado.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>Contenido en un apartado.</Aside>
<Aside type="caution">Contenido de precaución.</Aside>
<Aside type="tip">
Otro tipo de contenido también es compatible en los apartados.
``` js// Por ejemplo, un fragmento de código.```
</Aside>
<Aside type="danger">No des tu contraseña a nadie.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}Contenido en un apartado.{% /aside %}
{% aside type="caution" %}Contenido de precaución.{% /aside %}
{% aside type="tip" %}Otro tipo de contenido también es compatible en los apartados.
``` js// Por ejemplo, un fragmento de código.```{% /aside %}
{% aside type="danger" %}No des tu contraseña a nadie.{% /aside %}
```
*Preview*

Starlight también proporciona una sintaxis personalizada para renderizar apartados en Markdown y MDX como una alternativa al componente `<Aside>`.
Ver la guía [“Redacción de contenido en Markdown”](/es/guides/authoring-content/#apartados) para obtener detalles de la sintaxis personalizada.
### Usa títulos personalizados <a id="usa-títulos-personalizados"></a>

Sobreescribe los títulos predeterminados de los apartados usando el atributo [`title`](#title).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="¡Cuidado!">  Una advertencia *con* un título personalizado.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="¡Cuidado!" %}Una advertencia *con* un título personalizado.{% /aside %}
```
*Preview*

### Usar iconos personalizados <a id="usar-iconos-personalizados"></a>

Para sobreescribir los iconos predeterminados de los apartados, utiliza el atributo [`icon`](#icon) y asígnale el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  Una sugerencia *con* un icono personalizado.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}Una sugerencia *con* un icono personalizado.{% /aside %}
```
*Preview*

## Props de `<Aside>` <a id="props-de-aside"></a>

**Implementación:** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
El componente `<Aside>` acepta las siguientes propiedades:
### `type` <a id="type"></a>

**tipo:** `'note' | 'tip' | 'caution' | 'danger'`  

**por defecto:** `'note'`
El tipo de apartado a mostrar:
- apartados `note` (el predeterminado) son azules y muestran un icono de información.
- apartados `tip` son morados y muestran un icono de cohete.
- apartados `caution` son amarillos y muestran un icono de advertencia.
- apartados `danger` son rojos y muestran un icono de advertencia octogonal.

### `title` <a id="title"></a>

**tipo:** `string`
El título del apartado a mostrar.
Si `title` no está establecido, se usará el título predeterminado para el `type` actual del apartado.
### `icon` <a id="icon"></a>

**tipo:** [`StarlightIcon`](/es/reference/icons/#tipo-starlighticon)
Un apartado puede incluir un atributo `icon` con el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).