---
title: Insignias | Starlight
source_url: https://starlight.astro.build/es/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:38.539499Z'
content_hash: 710d21d37b99e9a7988b37c3c04d692cbc8dd03594170b203e43ffeb78e54b30
breadcrumbs: []
parent: null
order: 88
license: null
---

# Insignias <a id="_top"></a>

Para mostrar pequeñas piezas de información, como un estado o categoría, usa el componente `<Badge>`.
*Preview*
Nuevo

## Importación <a id="importación"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra una insignia usando el componente `<Badge>` y pasa el contenido que deseas mostrar al atributo [`text`](#text) del componente `<Badge>`.
Por defecto, la insignia usará el color de acento del tema de tu sitio.
Para usar un color de insignia integrado, establece el atributo [`variant`](#variant) en uno de los valores admitidos.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Nota" variant="note" />- <Badge text="Éxito" variant="success" />- <Badge text="Consejo" variant="tip" />- <Badge text="Precaución" variant="caution" />- <Badge text="Peligro" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Nota" variant="note" /%}- {% badge text="Éxito" variant="success" /%}- {% badge text="Consejo" variant="tip" /%}- {% badge text="Precaución" variant="caution" /%}- {% badge text="Peligro" variant="danger" /%}
```
*Preview*

- 
Nota

- 
Éxito

- 
Consejo

- 
Precaución

- 
Peligro


### Usa diferentes tamaños <a id="usa-diferentes-tamaños"></a>

Usa el atributo [`size`](#size) para controlar el tamaño del texto de la insignia.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Nuevo" size="small" />- <Badge text="Nuevo y mejorado" size="medium" />- <Badge text="Nuevo, mejorado y grande" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Nuevo" size="small" /%}- {% badge text="Nuevo y mejorado" size="medium" /%}- {% badge text="Nuevo, mejorado y grande" size="large" /%}
```
*Preview*

- 
Nuevo

- 
Nuevo y mejorado

- 
Nuevo, mejorado y grande


### Personaliza las insignias <a id="personaliza-las-insignias"></a>

Personaliza las insignias usando cualquier otro atributo `<span>` como `class` o `style` con CSS personalizado.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="Personalizado" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="Personalizado" variant="success" style="font-style: italic;" /%}
```
*Preview*
Personalizado

## Props de `<Badge>` <a id="props-de-badge"></a>

**Implementación:** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
El componente `<Badge>` acepta las siguientes propiedades y también cualquier [otro atributo `<span>`](https://developer.mozilla.org/es/docs/Web/HTML/Atributos_globales):
### `text` <a id="text"></a>

**requerido**  

**tipo:** `string`
El contenido de texto que se mostrará en la insignia.
### `variant` <a id="variant"></a>

**tipo:** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**por defecto:** `'default'`
El color de la insignia a usar: `note` (azul), `tip` (morado), `danger` (rojo), `caution` (naranja), `success` (verde) o `default` (color de acento del tema).
### `size` <a id="size"></a>

**tipo:** `'small' | 'medium' | 'large'`
Define el tamaño de la insignia a mostrar.