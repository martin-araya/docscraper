---
title: Usando Componentes | Starlight
source_url: https://starlight.astro.build/es/components/using-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:28.669058Z'
content_hash: 301188fab0035ab3580a886ef7536efb673593ac867f3deb60116b8b5028f18e
breadcrumbs: []
parent: null
order: 98
license: null
---

# Usando Componentes <a id="_top"></a>

Los componentes te permiten reutilizar fácilmente un fragmento de UI o estilos de manera consistente.
Los ejemplos pueden incluir una tarjeta de enlace o un incrustado de YouTube.
Starlight admite el uso de componentes en archivos [MDX](https://mdxjs.com/) y [Markdoc](https://markdoc.dev/) y proporciona algunos componentes comunes para que los uses.
[Conoce más sobre la construcción de componentes en la documentación de Astro](https://docs.astro.build/es/basics/astro-components/).
## Usando un componente en MDX <a id="usando-un-componente-en-mdx"></a>

Puedes usar un componente importándolo en tu archivo MDX y luego renderizándolo como una etiqueta JSX.
Estos se ven como etiquetas HTML pero comienzan con una letra mayúscula que coincide con el nombre en tu declaración de `import`:
*src/content/docs/example.mdx*

```text
---title: Bienvenido a mi documentación---
import { Icon } from '@astrojs/starlight/components';import CustomCard from '../../components/CustomCard.astro';
<Icon name="open-book" />
<CustomCard>  Los componentes también pueden contener **contenido anidado**.</CustomCard>
```

Debido a que Starlight está impulsado por Astro, puedes agregar soporte para componentes construidos con cualquier [framework de UI compatible (React, Preact, Svelte, Vue, Solid y Alpine)](https://docs.astro.build/es/guides/framework-components/) en tus archivos MDX.
Aprende más sobre [usar componentes en MDX](https://docs.astro.build/es/guides/integrations-guide/mdx/#using-components-in-mdx) en la documentación de Astro.
## Usando un componente en Markdoc <a id="usando-un-componente-en-markdoc"></a>

Agrega soporte para la creación de contenido en Markdoc siguiendo nuestra [guía de configuración de Markdoc](/es/guides/authoring-content/#markdoc).
Usando el preset de Starlight Markdoc, puedes usar los componentes incorporados de Starlight con la sintaxis de etiqueta de Markdoc `{% %}`.
A diferencia de MDX, los componentes en Markdoc no necesitan ser importados.
El siguiente ejemplo renderiza el [componente de tarjeta](/es/components/cards/) de Starlight en un archivo Markdoc:
*src/content/docs/example.mdoc*

```text
---title: Bienvenido a mi documentación---
{% card title="Estrellas" icon="star" %}Sirius, Vega, Betelgeuse{% /card %}
```

Ver la [documentación de integración de Astro Markdoc](https://docs.astro.build/es/guides/integrations-guide/markdoc/#render-components) para más información sobre cómo usar componentes en archivos Markdoc.
## Componentes incorporados <a id="componentes-incorporados"></a>

Starlight proporcona componentes integrados para casos de uso comunes en la documentación.
Estos componentes están disponibles en el paquete `@astrojs/starlight/components` en archivos MDX y en el [preset de Starlight Markdoc](/es/guides/authoring-content/#markdoc) en archivos Markdoc.
Ve la barra lateral para una lista de componentes disponibles y cómo usarlos.
## Compatibilidad con los estilos de Starlight <a id="compatibilidad-con-los-estilos-de-starlight"></a>

Starlight aplica estilos predeterminados a tu contenido de Markdown, por ejemplo, agregando márgenes entre elementos.
Si estos estilos entran en conflicto con la apariencia de tu componente, establece la clase `not-content` en tu componente para deshabilitarlos.
*src/components/Example.astro*

```text
<div class="not-content">  <p>No se ve afectado por los estilos predeterminados de Starlight.</p></div>
```

## Props de componentes <a id="props-de-componentes"></a>

Usa el tipo [`ComponentProps`](https://docs.astro.build/es/guides/typescript/#tipo-componentprops) de `astro/types` para hacer referencia a las `Props` aceptadas por un componente incluso si no están exportadas por el componente en sí.
Esto puede ser util al envolver o extender un componente existente.
El siguiente ejemplo usa `ComponentProps` para obtener el tipo de las props aceptadas por el componente `Badge` incorporado de Starlight:
*src/components/Example.astro*

```text
---import type { ComponentProps } from 'astro/types';import { Badge } from '@astrojs/starlight/components';
type BadgeProps = ComponentProps<typeof Badge>;---
```