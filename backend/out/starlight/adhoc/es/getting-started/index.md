---
title: Empezando | Starlight
source_url: https://starlight.astro.build/es/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:34.645923Z'
content_hash: f82f839fbe9d9f2d53b10ab8624b3d7cd5dd89dd99547dbc8d94893d4c54ee23
breadcrumbs: []
parent: null
order: 100
license: null
---

# Empezando <a id="_top"></a>

Starlight es un tema de documentación completo construido sobre el framework [Astro](https://astro.build).
Esta guía te ayudará a comenzar con un nuevo proyecto.
Consulta las [instrucciones de configuración manual](/es/manual-setup/) para agregar Starlight a un proyecto de Astro existente.
## Inicio rápido <a id="inicio-rápido"></a>

### Crea un nuevo proyecto <a id="crea-un-nuevo-proyecto"></a>

Crea un nuevo proyecto de Astro + Starlight ejecutando el siguiente comando en tu terminal:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight
```

Esto creará un nuevo [directorio de proyecto](/es/guides/project-structure/) con todos los archivos y configuraciones necesarios para tu sitio.
### Inicia el servidor de desarrollo <a id="inicia-el-servidor-de-desarrollo"></a>

Cuando trabajas localmente, el [servidor de desarrollo de Astro](https://docs.astro.build/es/reference/cli-reference/#astro-dev) te permite previsualizar tu trabajo y actualiza automáticamente tu navegador cuando realizas cambios.
Dentro del directorio de tu proyecto, ejecuta el siguiente comando para iniciar el servidor de desarrollo:
<!-- tab: npm -->

```sh
npm run dev
```
<!-- tab: pnpm -->

```sh
pnpm dev
```
<!-- tab: Yarn -->

```sh
yarn dev
```

Esto imprimirá un mensaje en tu terminal con la URL de la vista previa local.
Abre esta URL para comenzar a navegar por tu sitio.
### Añade contenido <a id="añade-contenido"></a>

Starlight está listo para que añadas nuevo contenido o ¡traigas tus archivos existentes!.
Agrega nuevas páginas a tu sitio web creando archivos Markdown en el directorio `src/content/docs/`.
Lee más sobre el enrutamiento basado en archivos y el soporte para archivos MDX y Markdoc en la [Guía de Páginas](/es/guides/pages/)
### Siguientes pasos <a id="siguientes-pasos"></a>

- **Configura:** Aprende acerca de las opciones comunes en [“Personalizando Starlight”](/es/guides/customization/).
- **Navega:** Configura tu barra lateral siguiendo la guía [“Barra Lateral de Navegación”](/es/guides/sidebar/).
- **Componentes:** Descubre tarjetas incorporadas, pestañas y más en la guía [“Componentes”](/es/components/using-components/).
- **Extender:** Explora los plugins de la comunidad en nuestros catálogos de [“Plugins”](/es/resources/plugins/) y [“Temas”](/es/resources/themes/).
- **Despliega:** Publica tu trabajo siguiendo la guía [“Despliega tu sitio”](https://docs.astro.build/es/guides/deploy/) en la documentación de Astro.

## Actualizando Starlight <a id="actualizando-starlight"></a>

Starlight es una integración Astro. Puedes actualizarlo y otros paquetes de Astro ejecutando el siguiente comando en tu terminal:
<!-- tab: npm -->

```sh
npx @astrojs/upgrade
```
<!-- tab: pnpm -->

```sh
pnpm dlx @astrojs/upgrade
```
<!-- tab: Yarn -->

```sh
yarn dlx @astrojs/upgrade
```

Consulta el [registro de cambios de Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) para obtener una lista completa de los cambios realizados en cada versión.
## Solución de problemas de Starlight <a id="solución-de-problemas-de-starlight"></a>

Utiliza las páginas de referencia de [configuración del proyecto](/es/reference/configuration/) y [configuración del frontmatter de páginas individuales](/es/reference/frontmatter/) para asegurarte de que tu sitio de Starlight esté configurado y funcione correctamente.
Consulta las guías en la barra lateral para obtener ayuda en la adición de contenido y personalización de tu sitio de Starlight.
Si no encuentras la respuesta en la documentación, visita la [documentación completa de Astro](https://docs.astro.build/es/) para obtener la documentación completa de Astro.
Es posible que tu pregunta se responda comprendiendo cómo funciona Astro en general, debajo de este tema Starlight.
También puedes revisar cualquier problema conocido de [Starlight en GitHub](https://github.com/withastro/starlight/issues) y obtener ayuda en el [Discord de Astro](https://astro.build/chat/) de nuestra activa y amigable comunidad. ¡Publica preguntas en nuestro foro `#support` con la etiqueta “starlight” o visita nuestro canal dedicado `#starlight` para discutir el desarrollo actual y más!