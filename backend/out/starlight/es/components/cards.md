
# Tarjetas <a id="_top"></a>

Para mostrar contenido en una caja que coincida con los estilos de Starlight, usa el componente `<Card>`.
*Preview*

Lunas
Io, Europa, Ganymede
## Importación <a id="importación"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra una tarjeta usando el componente `<Card>` y proporciona un [`title`](#title) para la tarjeta.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Revisa esto">Contenido interesante que deseas destacar.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Revisa esto" %}Contenido interesante que deseas destacar.{% /card %}
```
*Preview*

Revisa esto
Contenido interesante que deseas destacar.
### Agregar iconos a las tarjetas <a id="agregar-iconos-a-las-tarjetas"></a>

Incluye un icono en una tarjeta usando el atributo [`icon`](#icon) establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Estrellas" icon="star">  Sirius, Vega, Betelgeuse</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Estrellas" icon="star" %}Sirius, Vega, Betelgeuse{% /card %}
```
*Preview*

Estrellas
Sirius, Vega, Betelgeuse
### Agrupar tarjetas <a id="agrupar-tarjetas"></a>

Muestra varias tarjetas una al lado de la otra cuando hay suficiente espacio agrupándolas con el componente [`<CardGrid>`](/es/components/card-grids/).
Consulta la guía [“Agrupar tarjetas”](/es/components/card-grids/#agrupar-tarjetas) para un ejemplo.
## Props de `<Card>` <a id="props-de-card"></a>

**Implementación:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
El componente `<Card>` acepta las siguientes propiedades:
### `title` <a id="title"></a>

**requerido**  

**tipo:** `string`
El título de la tarjeta a mostrar.
### `icon` <a id="icon"></a>

**tipo:** `string`
Una tarjeta puede incluir un atributo `icon` establecido en el nombre de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).