---
title: Barra Lateral de Navegación | Starlight
source_url: https://starlight.astro.build/es/guides/sidebar
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:42.221908Z'
content_hash: 8bc9e0cb31aed5cb4cec4028668a789935df91971a4c482d44daa5ca7514b4ad
breadcrumbs: []
parent: null
order: 109
license: null
---

# Barra Lateral de Navegación <a id="_top"></a>

Una barra lateral bien organizada es clave para una buena documentación, ya que es una de las principales formas en que los usuarios navegarán por su sitio. Starlight proporciona un conjunto completo de opciones para personalizar el diseño y el contenido de tu barra lateral.
## Barra lateral predeterminada <a id="barra-lateral-predeterminada"></a>

Por defecto, Starlight generará automáticamente una barra lateral basada en la estructura del sistema de archivos de tu documentación, utilizando la propiedad `title` de cada archivo como entrada de la barra lateral.
Por ejemplo, dada la siguiente estructura de archivos:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md
      - 

> **stars/**

        - betelgeuse.md

La siguiente barra lateral se generará automáticamente:
- 

> **constellations**

  - [Andrómeda](#_)
  - [Orión](#_)
- 

> **stars**

  - [Betelgeuse](#_)

Aprende más sobre las barras laterales generadas automáticamente en la sección [grupos autogenerados](#grupos-autogenerados).
## Agregar enlaces y grupos de enlaces <a id="agregar-enlaces-y-grupos-de-enlaces"></a>

Para configurar los enlaces de tu barra lateral y grupos de enlaces (dentro de un encabezado plegable), usa la propiedad [`starlight.sidebar`](/es/reference/configuration/#sidebar) en `astro.config.mjs`.
Combinando enlaces y grupos, puedes crear una amplia variedad de diseños de barra lateral.
### Enlaces internos <a id="enlaces-internos"></a>

Agrega un enlace a una página en `src/content/docs/` usando un objeto con la propiedad `slug`.
El título de la página vinculada se utilizará como etiqueta de forma predeterminada.
Por ejemplo, con la siguiente configuración:
```js
starlight({  sidebar: [    { slug: 'constellations/andromeda' },    { slug: 'constellations/orion' },  ],});
```

Y la siguiente estructura de archivos:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md

La siguiente barra lateral se generará automáticamente:
- [Andrómeda](#_)
- [Orión](#_)

Para sobreescribir los valores inferidos del frontmatter de una página vinculada, puedes agregar las propiedades `label`, [`translations`](#internacionalizaci%C3%B3n) y [`attrs`](#atributos-html-personalizados).
Ve [“Personalización de enlaces autogenerados”](#personalizaci%C3%B3n-de-enlaces-autogenerados-en-el-frontmatter) para más detalles sobre cómo controlar la apariencia de la barra lateral desde el frontmatter de la página.
#### Atajo para enlaces internos <a id="atajo-para-enlaces-internos"></a>

Los enlaces internos también se pueden especificar proporcionando solo un string para el slug de la página como un atajo.
Por ejemplo, la siguiente configuración es equivalente a la configuración anterior, que usaba `slug`:
```js
starlight({  sidebar: ['constellations/andromeda', 'constellations/orion'],});
```

### Otros enlaces <a id="otros-enlaces"></a>

Agrega un enlace a una página externa o un enlace que no sea de documentación usando un objeto con las propiedades `label` y `link`.
```js
starlight({  sidebar: [    // Un enlace a una página que no sea de documentación en este sitio.    { label: 'Tienda de Meteoritos', link: '/shop/' },    // Un enlace externo al sitio web de la NASA.    { label: 'NASA', link: 'https://www.nasa.gov/' },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- [Tienda de Meteoritos](#_)
- [NASA](https://www.nasa.gov/)

### Grupos <a id="grupos"></a>

Puedes agregar una estructura a tu barra lateral agrupando enlaces relacionados bajo un encabezado plegable.
Los Grupos pueden contener tanto enlaces como otros subgrupos.
Agrega un grupo usando un objeto con las propiedades `label` y `items`.
La `label` se utilizará como encabezado del grupo.
Agrega enlaces o subgrupos al arreglo `items`.
```js
starlight({  sidebar: [    // Un grupo de enlaces etiquetado "Constelaciones".    {      label: 'Constelaciones',      items: [        'constellations/carina',        'constellations/centaurus',        // Un grupo anidado de enlaces para constelaciones estacionales.        {          label: 'Estacional',          items: [            'constellations/andromeda',            'constellations/orion',            'constellations/ursa-minor',          ],        },      ],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Constelaciones**

  - [Carina](#_)
  - [Centaurus](#_)
  - 

> **Estacional**

    - [Andrómeda](#_)
    - [Orión](#_)
    - [Osa Menor](#_)

### Grupos autogenerados <a id="grupos-autogenerados"></a>

Starlight puede generar automáticamente un grupo en tu barra lateral basado en un directorio de tu documentación.
Esto es útil cuando no deseas ingresar manualmente cada elemento de la barra lateral en un grupo.
Por defecto, las páginas se ordenan en orden alfabético según el [`id`](/es/reference/route-data/#id) del archivo.
Agrega un grupo autogenerado usando un objeto con la propiedad `autogenerate`.
Tu configuración `autogenerate` debe especificar el `directory` para usar en las entradas de la barra lateral.
Por ejemplo, con la siguiente configuración:
```js
starlight({  sidebar: [    {      label: 'Constelaciones',      // Un grupo de enlaces autogenerados para el directorio 'constellations'.      items: [{ autogenerate: { directory: 'constellations' } }],    },  ],});
```

Y la siguiente estructura de archivos:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

La siguiente barra lateral se generará automáticamente:
- 

> **Constelaciones**

  - [Carina](#_)
  - [Centaurus](#_)
  - 

> **seasonal**

    - [Andrómeda](#_)

## Personalización de enlaces autogenerados en el frontmatter <a id="personalización-de-enlaces-autogenerados-en-el-frontmatter"></a>

Usa el campo [`sidebar`](/es/reference/frontmatter/#sidebar) en las páginas individuales para personalizar los enlaces autogenerados.
Las opciones del frontmatter de la barra lateral te permiten establecer una [etiqueta personalizada](/es/reference/frontmatter/#label), usar los [atributos personalizados](/es/reference/frontmatter/#attrs) o agregar una [insignia](/es/reference/frontmatter/#badge) a un enlace, [ocultar](/es/reference/frontmatter/#hidden) un enlace de la barra lateral o definir un [peso de ordenación personalizado](/es/reference/frontmatter/#order).
*src/content/docs/example.md*

```md
---title: Mi páginasidebar:  # Configura una etiqueta personalizada para el enlace  label: Etiqueta personalizada de la barra lateral  # Establece un orden personalizado para el enlace (los números más bajos se muestran más arriba)  order: 2  # Agrega una insignia al enlace  badge:    text: Nuevo    variant: tip---
```

Un grupo autogenerado que incluye una página con el frontmatter anterior generará la siguiente barra lateral:
- 

> **Guías**

  - [Una página](#_)
  - [Etiqueta personalizada de la barra lateralNuevo](#_)
  - [Otra página](#_)

## Insignias <a id="insignias"></a>

Los enlaces, grupos y grupos autogenerados también pueden incluir una propiedad `badge` para mostrar una insignia junto a la etiqueta del enlace.
```js
starlight({  sidebar: [    {      label: 'Estrellas',      items: [        // Un enlace con una insignia "Supergigante".        {          slug: 'stars/persei',          badge: 'Supergigante',        },      ],    },    // Un grupo autogenerado con una insignia "Obsoleto".    {      label: 'Moons',      badge: 'Obsoleto',      items: [{ autogenerate: { directory: 'moons' } }],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Estrellas**

  - [PerseiSupergigante](#_)
- 

> **LunasObsoleto**

  - [Ío](#_)
  - [Europa](#_)
  - [Ganímedes](#_)

### Variantes de insignia y estilos personalizados <a id="variantes-de-insignia-y-estilos-personalizados"></a>

Personaliza el estilo de la insignia usando un objeto con las propiedades `text`, `variant` y `class`.
La propiedad `text` representa el contenido a mostrar (por ejemplo, “Nuevo”).
Por defecto, la insignia usará el color de acento de tu sitio. Para usar un estilo de insignia integrado, establece la propiedad `variant` en uno de los siguientes valores: `note`, `tip`, `danger`, `caution` o `success`.
Opcionalmente, puedes crear un estilo de insignia personalizado estableciendo la propiedad `class` en un nombre de clase CSS.
```js
starlight({  sidebar: [    {      label: 'Estrellas',      items: [        // Un enlace con una insignia "Stub" amarilla.        {          slug: 'stars/sirius',          badge: { text: 'Stub', variant: 'caution' },        },      ],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Estrellas**

  - [SirioStub](#_)

Aprende más sobre [el uso y la personalización de insignias](/es/components/badges/#uso).
## Atributos HTML personalizados <a id="atributos-html-personalizados"></a>

Los enlaces también pueden incluir una propiedad `attrs` para agregar atributos HTML personalizados al elemento de enlace.
En el siguiente ejemplo, `attrs` se usa para agregar un atributo `target="_blank"`, de modo que el enlace se abra en una nueva pestaña, y para aplicar un atributo `style` personalizado para poner en cursiva la etiqueta del enlace:
```js
starlight({  sidebar: [    {      label: 'Recursos',      items: [        // Un enlace externo al sitio web de la NASA que se abre en una nueva pestaña.        {          label: 'NASA',          link: 'https://www.nasa.gov/',          attrs: { target: '_blank', style: 'font-style: italic' },        },      ],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Recursos**

  - [NASA](https://www.nasa.gov/)

### Atributos HTML personalizados para enlaces autogenerados <a id="atributos-html-personalizados-para-enlaces-autogenerados"></a>

Personaliza los atributos HTML de todos los [enlaces autogenerados](#grupos-autogenerados) definiendo la propiedad `attrs` en la configuración de `autogenerate`.
Las páginas individuales pueden especificar atributos personalizados usando el [campo de frontmatter `sidebar.attrs`](/es/reference/frontmatter/#attrs), que se combinarán con la configuración de `autogenerate.attrs`.
Por ejemplo, con la siguiente configuración:
```js
starlight({  sidebar: [    {      autogenerate: {        // Genera enlaces automáticamente para el directorio 'constellations'.        directory: 'constellations',        // Aplica cursiva a todas las etiquetas de enlaces autogenerados.        attrs: { style: 'font-style: italic' },      },    },  ],});
```

Y la siguiente estructura de archivos:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

Se generará la siguiente barra lateral con todos los enlaces autogenerados en cursiva:
- [Carina](#_)
- [Centaurus](#_)
- 

> **seasonal**

  - [Andromeda](#_)

## Internacionalización <a id="internacionalización"></a>

Usa la propiedad `translations` en las entradas de enlace y grupo para traducir la etiqueta del enlace o grupo para cada idioma compatible especificando una etiqueta de idioma [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags), p. ej. `"en"`, `"ar"`, o `"zh-CN"`, como clave, y la etiqueta traducida como valor.
La propiedad `label` se utilizará para el idioma predeterminado y para los idiomas sin traducción.
```js
starlight({  sidebar: [    {      label: 'Constelaciones',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          label: 'Andrómeda',          translations: {            'pt-BR': 'Andrômeda',          },          slug: 'constellations/andromeda',        },        {          label: 'Escorpio',          translations: {            'pt-BR': 'Escorpião',          },          slug: 'constellations/scorpius',        },      ],    },  ],});
```

Navegar por la documentación en portugués de Brasil generará la siguiente barra lateral:
- 

> **Constelação**

  - [Andrômeda](#_)
  - [Escorpião](#_)

### Internacionalización con enlaces internos <a id="internacionalización-con-enlaces-internos"></a>

[Los Enlaces internos](#enlaces-internos) utilizarán automáticamente los títulos de página traducidos del frontmatter de contenido de forma predeterminada:
```js
starlight({  sidebar: [    {      label: 'Constellations',      translations: {        'pt-BR': 'Constelações',      },      items: [        { slug: 'constellations/andromeda' },        { slug: 'constellations/scorpius' },      ],    },  ],});
```

Navegando por la documentación en portugués de Brasil generará la siguiente barra lateral:
- 

> **Constelações**

  - [Andrômeda](#_)
  - [Escorpião](#_)

En sitios multilingües, el valor de `slug` no incluye la parte del idioma de la
URL. Por ejemplo, si tienes páginas en `en/intro` y `pt-br/intro`, el slug es
`intro` al configurar la barra lateral.
### Internacionalización con insignias <a id="internacionalización-con-insignias"></a>

Para [insignias](#insignias), la propiedad `text` puede ser un string, o para sitios multilingües, un objeto con valores para cada idioma diferente.
Cuando se usa la forma de objeto, las claves deben ser etiquetas [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags) (p. ej. `en`, `ar`, o `zh-CN`):
```js
starlight({  sidebar: [    {      label: 'Constellations',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          slug: 'constellations/andromeda',          badge: {            text: {              en: 'New',              'pt-BR': 'Novo',            },          },        },      ],    },  ],});
```

Navegando por la documentación en portugués de Brasil generará la siguiente barra lateral:
- 

> **Constelações**

  - [AndrômedaNovo](#_)

## Grupos colapsables <a id="grupos-colapsables"></a>

Los grupos de enlaces pueden colapsarse por defecto estableciendo la propiedad `collapsed` en `true`.
```js
starlight({  sidebar: [    {      label: 'Constelaciones',      // Contrae el grupo de forma predeterminada.      collapsed: true,      items: ['constellations/andromeda', 'constellations/orion'],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Constelaciones**

  - [Andrómeda](#_)
  - [Orion](#_)

[Los subgrupos autogenerados](#grupos-autogenerados) también puede contraerse de forma predeterminada al establecer la propiedad `autogenerate.collapsed` en `true`:
```js
starlight({  sidebar: [    {      label: 'Constelaciones',      items: [        {          autogenerate: {            directory: 'constellations',            // Colapsa los subgrupos autogenerados de forma predeterminada.            collapsed: true,          },        },      ],    },  ],});
```

La configuración anterior genera la siguiente barra lateral:
- 

> **Constelaciones**

  - [Carina](#_)
  - [Centaurus](#_)
  - 

> **seasonal**

    - [Andromeda](#_)