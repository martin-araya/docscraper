---
title: Pestañas | Starlight
source_url: https://starlight.astro.build/es/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:18.728825Z'
content_hash: 841c572b8a8b732be2f61dc4e48407063156748251564826bef87839ac6ec5ee
breadcrumbs: []
parent: null
order: 97
license: null
---

# Pestañas <a id="_top"></a>

Para crear una interfaz con pestañas usa los componentes `<Tabs>` y `<TabItem>`.
Las pestañas son útiles para agrupar información equivalente donde un usuario solo necesita ver una de varias opciones.
*Preview*

<!-- tab: Estrellas -->
Sirius, Vega, Betelgeuse
<!-- tab: Lunas -->
Io, Europa, Ganymede

## Importación <a id="importación"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra una interfaz con pestañas usando los componentes `<Tabs>` y `<TabItem>`.
Cada `<TabItem>` debe tener una [`label`](#label) para mostrar a los usuarios.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Estrellas">Sirius, Vega, Betelgeuse</TabItem>  <TabItem label="Lunas">Io, Europa, Ganymede</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Estrellas" %}Sirius, Vega, Betelgeuse{% /tabitem %}
{% tabitem label="Lunas" %}Io, Europa, Ganymede{% /tabitem %}{% /tabs %}
```
*Preview*

<!-- tab: Estrellas -->
Sirius, Vega, Betelgeuse
<!-- tab: Lunas -->
Io, Europa, Ganymede

### Sincronizar pestañas <a id="sincronizar-pestañas"></a>

Mantén sincronizados varios grupos de pestañas agregando el atributo [`syncKey`](#synckey).
Todos las `<Tabs>` en una página con el mismo valor de `syncKey` mostrarán la misma etiqueta activa.
Esto permite que el lector elija una vez (por ejemplo, su sistema operativo o administrador de paquetes) y vea su elección persistida a través de las navegaciones de página.
Para sincronizar pestañas relacionadas, agrega una propiedad `syncKey` idéntica a cada componente `<Tabs>` y asegúrate de que todos usen las mismas etiquetas `<TabItem>`:
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_Algunas estrellas:_
<Tabs syncKey="constelaciones">  <TabItem label="Orion">Bellatrix, Rigel, Betelgeuse</TabItem>  <TabItem label="Gemini">Pollux, Castor A, Castor B</TabItem></Tabs>
_Algunos exoplanetas:_
<Tabs syncKey="constelaciones">  <TabItem label="Orion">HD 34445 b, Gliese 179 b, Wasp-82 b</TabItem>  <TabItem label="Gemini">Pollux b, HAT-P-24b, HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_Algunas estrellas:_
{% tabs syncKey="constelaciones" %}{% tabitem label="Orion" %}Bellatrix, Rigel, Betelgeuse{% /tabitem %}
{% tabitem label="Gemini" %}Pollux, Castor A, Castor B{% /tabitem %}{% /tabs %}
_Algunos exoplanetas:_
{% tabs syncKey="constelaciones" %}{% tabitem label="Orion" %}HD 34445 b, Gliese 179 b, Wasp-82 b{% /tabitem %}
{% tabitem label="Gemini" %}Pollux b, HAT-P-24b, HD 50554 b{% /tabitem %}{% /tabs %}
```
*Preview*

*Algunas estrellas:*
<!-- tab: Orion -->
Bellatrix, Rigel, Betelgeuse
<!-- tab: Gemini -->
Pollux, Castor A, Castor B

*Algunos exoplanetas:*
<!-- tab: Orion -->
HD 34445 b, Gliese 179 b, Wasp-82 b
<!-- tab: Gemini -->
Pollux b, HAT-P-24b, HD 50554 b

### Agregar iconos a las pestañas <a id="agregar-iconos-a-las-pestañas"></a>

Incluye un icono en un elemento de pestaña usando el atributo [`icon`](#icon) establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos) para mostrar un icono junto a la etiqueta.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Estrellas" icon="star">    Sirius, Vega, Betelgeuse  </TabItem>  <TabItem label="Lunas" icon="moon">    Io, Europa, Ganymede  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Estrellas" icon="star" %}Sirius, Vega, Betelgeuse{% /tabitem %}
{% tabitem label="Lunas" icon="moon" %}Io, Europa, Ganymede{% /tabitem %}{% /tabs %}
```
*Preview*

<!-- tab: Estrellas -->

Sirius, Vega, Betelgeuse
<!-- tab: Lunas -->

Io, Europa, Ganymede
## Props de `<Tabs>` <a id="props-de-tabs"></a>

**Implementación:** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
El componente `<Tabs>` agrupa varios componentes `<TabItem>` y acepta las siguientes propiedades:
### `syncKey` <a id="synckey"></a>

**tipo:** `string`
Una clave utilizada para mantener sincronizados varios grupos de pestañas en varias páginas.
## Props de `<TabItem>` <a id="props-de-tabitem"></a>

**Implementación:** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
Un conjunto de pestañas está compuesto por elementos de pestaña, cada uno con las siguientes propiedades:
### `label` <a id="label"></a>

**requerido**  

**tipo:** `string`
Un elemento de pestaña debe incluir un atributo `label` establecido en el texto que se mostrará en la pestaña.
### `icon` <a id="icon"></a>

**tipo:** `string`
Cada elemento de pestaña puede incluir un atributo `icon` establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos) para mostrar un icono junto a la etiqueta.