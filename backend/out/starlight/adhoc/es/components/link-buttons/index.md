---
title: Botones de enlace | Starlight
source_url: https://starlight.astro.build/es/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:12.699362Z'
content_hash: cee7d3733030f7c8d4907777ba83fe67d863dfd33195f327a1001aa7651ea8c6
breadcrumbs: []
parent: null
order: 94
license: null
---

# Botones de enlace <a id="_top"></a>

Para mostrar enlaces de llamada a la acción visualmente distintos, usa el componente `<LinkButton>`.
*Preview*
[Lee la documentación](/es/getting-started/)

## Importación <a id="importación"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Usa el componente `<LinkButton>` para mostrar un enlace de llamada a la acción visualmente distinto.
Un botón de enlace es útil para dirigir a los usuarios al contenido más relevante o accionable y se usa a menudo en páginas de destino.
Un `<LinkButton>` requiere un atributo [`href`](#href).
Opcionalmente, personaliza la apariencia del botón de enlace usando el atributo [`variant`](#variant), que se puede establecer en `primary` (el valor predeterminado), `secondary` o `minimal`.
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/es/getting-started/">Comienza</LinkButton><LinkButton href="/es/reference/configuration/" variant="secondary">  Referencia de configuración</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/es/getting-started/" %}Comienza{% /linkbutton %}
{% linkbutton href="/es/reference/configuration/" variant="secondary" %}Referencia de configuración{% /linkbutton %}
```
*Preview*
[Comienza](/es/getting-started/)
[Referencia de configuración](/es/reference/configuration/)

### Agregar iconos a los botones de enlace <a id="agregar-iconos-a-los-botones-de-enlace"></a>

Incluye un icono en un botón de enlace usando el atributo [`icon`](#icon) establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
El atributo [`iconPlacement`](#iconplacement) se puede usar para colocar el icono antes del texto estableciéndolo en `start` (el valor predeterminado es `end`).
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build"  variant="secondary"  icon="external"  iconPlacement="start">  Relacionado: Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build"   variant="secondary"   icon="external"   iconPlacement="start" %}Relacionado: Astro{% /linkbutton %}
```
*Preview*
[Relacionado: Astro](https://docs.astro.build)

## Props de `<LinkButton>` <a id="props-de-linkbutton"></a>

**Implementación:** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
El componente `<LinkButton>` acepta las siguientes props y también cualquier [otro atributo `<a>`](https://developer.mozilla.org/es/docs/Web/HTML/Element/a):
### `href` <a id="href"></a>

**requerido**  

**tipo:** `string`
El URL al que apunta el botón de enlace.
### `variant` <a id="variant"></a>

**tipo:** `'primary' | 'secondary' | 'minimal'`  

**por defecto:** `'primary'`
La apariencia del botón de enlace.
Establece `primary` para un enlace de llamada a la acción prominente que usa el color de acento del tema, `secondary` para un enlace menos prominente o `minimal` para un enlace con un estilo mínimo.
### `icon` <a id="icon"></a>

**tipo:** `string`
Un botón de enlace puede incluir un atributo `icon` establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
### `iconPlacement` <a id="iconplacement"></a>

**tipo:** `'start' | 'end'`  

**por defecto:** `'end'`
Determina la ubicación del icono en relación con el texto del botón de enlace.