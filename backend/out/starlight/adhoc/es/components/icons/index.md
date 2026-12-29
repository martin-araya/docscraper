---
title: Iconos | Starlight
source_url: https://starlight.astro.build/es/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:37.511571Z'
content_hash: f792c526bc1915297d112f3a9c1e9920edb7d6e6b2559d0c437a3e759ef1c8ff
breadcrumbs: []
parent: null
order: 93
license: null
---

# Iconos <a id="_top"></a>

Para mostrar los iconos del [conjunto de iconos integrados](/es/reference/icons/#todos-los-iconos) de Starlight, usa el componente `<Icon>`.
*Preview*

## Importación <a id="importación"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra un icono usando el componente `<Icon>`.
Un icono requiere un [`name`](#name) establecido en [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos) y opcionalmente puede incluir un [`label`](#label) para proporcionar contexto a los lectores de pantalla.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="El logo de Starlight" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="El logo de Starlight" /%}
```
*Preview*

### Personalizar iconos <a id="personalizar-iconos"></a>

Los atributos [`size`](#size) y [`color`](#color) se pueden usar para ajustar la apariencia del icono utilizando unidades CSS y valores de color.
El atributo [`class`](#class) se puede usar para agregar clases CSS personalizadas al icono.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*Preview*

## Props de `<Icon>` <a id="props-de-icon"></a>

**Implementación:** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
El componente `<Icon>` acepta las siguientes propiedades:
### `name` <a id="name"></a>

**requerido**  

**tipo:** [`StarlightIcon`](/es/reference/icons/#tipo-starlighticon)
El nombre del icono a mostrar establecido en [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
### `label` <a id="label"></a>

**tipo:** `string`
Una etiqueta opcional para proporcionar contexto a las tecnologías de asistencia, como los lectores de pantalla.
Cuando no se establece `label`, el icono estará completamente oculto para las tecnologías de asistencia.
En este caso, asegúrate de que el contexto siga siendo comprensible sin el icono.
Por ejemplo, un enlace que contenga solo el icono **debe** incluir el atributo `label` para ser accesible, pero si un enlace contiene texto y el icono es puramente decorativo, omitir el `label` puede tener sentido.
### `size` <a id="size"></a>

**tipo:** `string`
El tamaño de un icono usando unidades CSS.
### `color` <a id="color"></a>

**tipo:** `string`
El color de un icono utilizando un valor de color CSS.
### `class` <a id="class"></a>

**tipo:** `string`
Personaliza las clases CSS para agregar al icono.