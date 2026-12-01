---
title: Actualiza a Astro v7 | Docs
source_url: https://docs.astro.build/es/guides/upgrade-to/v7
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:39.930032Z'
content_hash: 37b2d4bdafe518f4975f097cf1aed3d1f0f8f87eed189faf08527a990b7fc86c
breadcrumbs: []
parent: null
order: 167
license: null
source_type: file
extracted_at: '2026-11-30T21:39:39.930032+00:00'
---

# Actualiza a Astro v7 <a id="_top"></a>

Esta guía te ayudará a migrar de Astro v6 a Astro v7.
¿Necesitas actualizar primero un proyecto antiguo a la v6? Consulta nuestra [guía de migración anterior (EN)](/es/guides/upgrade-to/v6/).
¿Necesitas ver la documentación de la v6? Visita esta [versión anterior del sitio de documentación (copia de la v6 sin mantenimiento)](https://v6.docs.astro.build/es/).
## Actualizar Astro <a id="actualizar-astro"></a>
[Sección titulada «Actualizar Astro»](#actualizar-astro)

Actualiza la versión de Astro de tu proyecto a la última versión usando tu gestor de paquetes:
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Ventana de terminal*

```shell
# Actualiza Astro y las integraciones oficiales juntosnpx @astrojs/upgrade
```

*Ventana de terminal*

```shell
# Actualiza Astro y las integraciones oficiales juntospnpm dlx @astrojs/upgrade
```

*Ventana de terminal*

```shell
# Actualiza Astro y las integraciones oficiales juntosyarn dlx @astrojs/upgrade
```

También puedes [actualizar tus integraciones de Astro manualmente](/es/guides/integrations/#actualizaci%C3%B3n-manual) si es necesario, y es posible que también debas actualizar otras dependencias de tu proyecto.
Astro v7.0 incluye [cambios potencialmente incompatibles](#cambios-incompatibles), así como la eliminación de algunas funcionalidades previamente obsoletas.
Si tu proyecto no funciona como esperas después de actualizar a la v7.0, consulta esta guía para ver un resumen de todos los cambios incompatibles e instrucciones sobre cómo actualizar tu código.
Consulta [el registro de cambios de Astro](https://github.com/withastro/astro/blob/main/packages/astro/CHANGELOG.md) para ver las notas de la versión completas.
## Cambios incompatibles <a id="cambios-incompatibles"></a>
[Sección titulada «Cambios incompatibles»](#cambios-incompatibles)

### Actualizaciones de dependencias <a id="actualizaciones-de-dependencias"></a>
[Sección titulada «Actualizaciones de dependencias»](#actualizaciones-de-dependencias)

#### Vite 8 <a id="vite-8"></a>
[Sección titulada «Vite 8»](#vite-8)

Astro v7.0 actualiza a [Vite 8](https://vite.dev/blog/announcing-vite8) como servidor de desarrollo y empaquetador de producción.
##### ¿Qué debo hacer? <a id="qué-debo-hacer"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer)

Si usas plugins, configuración o APIs específicos de Vite, consulta la [guía de migración de Vite 8](https://es.vite.dev/guide/migration) para ver sus cambios incompatibles y actualiza tu proyecto según sea necesario.
La mayoría de los usuarios de Astro podrán actualizar sin cambios en el código de su proyecto. Este es principalmente un cambio incompatible para las integraciones y plugins de Astro que dependen de los componentes internos de Vite.
### Flags experimentales <a id="flags-experimentales"></a>
[Sección titulada «Flags experimentales»](#flags-experimentales)

Los flags experimentales te permiten activar funcionalidades mientras están en desarrollo temprano. Los siguientes flags experimentales se han eliminado en Astro 7.0 y ahora son estables, o el nuevo comportamiento por defecto.
Elimina estos flags experimentales de tu configuración de Astro si los usabas anteriormente:
*astro.config.mjs*

```js
import { defineConfig, logHandlers, memoryCache } from 'astro/config';
export default defineConfig({  experimental: {    logger: logHandlers.json({ pretty: true }),    queuedRendering: {      enabled: true,    },    rustCompiler: true,    advancedRouting: true,    cache: {      provider: memoryCache(),    },    routeRules: {      '/blog/[...path]': { maxAge: 300, swr: 60 },    },  },  cache: {    provider: memoryCache(),  },  routeRules: {    '/blog/[...path]': { maxAge: 300, swr: 60 },  },})
```

#### Funcionalidades experimentales ahora estables: <a id="funcionalidades-experimentales-ahora-estables"></a>
[Sección titulada «Funcionalidades experimentales ahora estables:»](#funcionalidades-experimentales-ahora-estables)

- `logger`: El nuevo sistema de registro ahora es estable y el flag experimental ya no es necesario para usarlo. Si usabas este flag, ahora puedes configurar tu logger directamente en el campo `logger` de nivel superior de tu configuración de Astro.
- `queuedRendering`: El renderizado en cola ahora es el comportamiento por defecto, y el flag experimental se ha eliminado. No es necesaria ninguna acción para activar esta funcionalidad en tu proyecto. Todos los proyectos se benefician ahora del rendimiento mejorado.
- `rustCompiler`: El compilador de Astro basado en Rust ahora es el compilador por defecto y el único, y reemplaza al compilador anterior basado en Go. Consulta [Compilador de Rust](#compilador-de-rust) para ver los detalles sobre los cambios de comportamiento que pueden afectar a tu proyecto.
- `advancedRouting`: El enrutamiento avanzado ahora está activado por defecto. Consulta la [guía de enrutamiento avanzado](/es/guides/routing/#enrutamiento-avanzado) para más información. Ten en cuenta que `src/fetch.ts` ahora es un [nombre de archivo reservado](#nombre-de-archivo-reservado-srcfetchts).
- `cache`: El almacenamiento en caché de rutas ahora es estable. Si usabas esta funcionalidad, actualiza tu configuración para mover `cache` y `routeRules` fuera del bloque `experimental`.

### Compilador de Rust <a id="compilador-de-rust"></a>
[Sección titulada «Compilador de Rust»](#compilador-de-rust)
[Implementación PR: feat!: make Rust compiler the default and only compiler (#16462)](https://github.com/withastro/astro/pull/16462)

Astro v7.0 reemplaza el compilador anterior basado en Go por un nuevo compilador basado en Rust. El nuevo compilador es más rápido, pero también es **más estricto con la sintaxis HTML inválida**. Las plantillas que antes se compilaban sin errores ahora pueden fallar.
El compilador de Rust aplica dos cambios clave:
1. **Las etiquetas sin cerrar ahora producen errores.** El compilador anterior aceptaba silenciosamente etiquetas HTML y de componentes sin cerrar. El compilador de Rust requiere que todos los elementos que no son void tengan su etiqueta de cierre correspondiente.
2. **El HTML semánticamente inválido ya no se corrige automáticamente.** El compilador anterior reordenaba o reestructuraba silenciosamente el HTML inválido para ajustarlo a la [especificación de análisis de HTML](https://html.spec.whatwg.org/multipage/parsing.html) (p. ej., sacando elementos de las etiquetas `<p>` cuando no se permiten elementos de bloque). El compilador de Rust no intenta corregir tu marcado y lo pasa tal cual, dejando que el navegador lo gestione. Esto puede provocar un resultado renderizado diferente para el marcado inválido que antes se toleraba.

#### ¿Qué debo hacer? <a id="qué-debo-hacer-1"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-1)

Ejecuta tu compilación después de actualizar. Si ves errores del compilador sobre tokens inesperados o etiquetas sin cerrar, añade las etiquetas de cierre que faltan:
```text
<!-- Antes: etiquetas sin cerrar que el compilador de Go aceptaba silenciosamente --><p>Hola mundo<p>Hola mundo</p>
<!-- Los elementos void como <br>, <img>, <input> y <hr> no necesitan etiquetas de cierre -->
```

```text
---import Layout from '../layouts/Layout.astro';---<Layout>  <p>Contenido aquí
<Layout>  <p>Contenido aquí</p></Layout>
```

Si tu HTML renderizado ha cambiado después de actualizar, revisa tus plantillas en busca de anidamientos HTML inválidos que el compilador anterior corregía silenciosamente. Por ejemplo, colocar un `<div>` dentro de un `<p>` es HTML inválido. El compilador anterior reestructuraba esto por ti, pero el compilador de Rust no lo hará:
```text
<!-- Anidamiento inválido: <div> no está permitido dentro de <p> --><!-- El navegador cerrará el <p> antes de tiempo, lo que puede romper tu diseño --><p>  <div>Esto no estará dentro del párrafo</div></p>
<!-- Solución: usa un contenedor válido --><div>  <div>Esto está correctamente anidado</div></div>
```

#### Diferencias en la salida de CSS <a id="diferencias-en-la-salida-de-css"></a>
[Sección titulada «Diferencias en la salida de CSS»](#diferencias-en-la-salida-de-css)

El compilador de Rust procesa el CSS de forma diferente, lo que puede causar diferencias visuales menores en tu resultado compilado:
- **Los valores de color pueden serializarse de forma diferente.** Los colores con nombre como `rebeccapurple` pueden convertirse en valores hexadecimales como `#639` en el CSS compilado. Esto no cambia la apariencia visual de tu sitio.
- **Los valores de `url()` pueden ganar o perder comillas.** Por ejemplo, `url(/path)` puede convertirse en `url('/path')` o viceversa. Esto no afecta a la funcionalidad.

Estas diferencias son cosméticas y no requieren ninguna acción, a menos que tengas pruebas o herramientas que dependan de una coincidencia exacta de cadenas de CSS.
### Nombre de archivo reservado: `src/fetch.ts` <a id="nombre-de-archivo-reservado-srcfetchts"></a>
[Sección titulada «Nombre de archivo reservado: src/fetch.ts»](#nombre-de-archivo-reservado-srcfetchts)

Astro v7.0 introduce el [enrutamiento avanzado](/es/guides/routing/#enrutamiento-avanzado), que usa `src/fetch.ts` (o `src/fetch.js`) como un nombre de archivo especial, similar a `src/middleware.ts`. Astro importará automáticamente este archivo para configurar el comportamiento del enrutamiento.
Si tu proyecto ya tiene un archivo `src/fetch.ts` usado para otros fines, Astro intentará procesarlo como una configuración de enrutamiento avanzado, lo que puede causar errores inesperados.
#### ¿Qué debo hacer? <a id="qué-debo-hacer-2"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-2)

Si tienes un archivo `src/fetch.ts` existente que no está relacionado con el enrutamiento avanzado, tienes dos opciones:
- **Configura `fetchFile`**: puedes especificar un nombre de archivo diferente o `null` para desactivar el enrutamiento avanzado. Esto es útil si quieres seguir usando `src/fetch.ts` para otro propósito, o si no necesitas las funcionalidades de enrutamiento avanzado:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  // especifica un archivo diferente para la configuración del enrutamiento avanzado:  fetchFile: './src/router.ts',  // o desactiva el enrutamiento avanzado por completo:  // fetchFile: null,});
```
- **Renombra tu archivo** a otro nombre (p. ej., `src/fetcher.ts`, `src/main.ts`), y actualiza las importaciones que hagan referencia a él.

### Nuevo procesador de Markdown por defecto: Sätteri <a id="nuevo-procesador-de-markdown-por-defecto-sätteri"></a>
[Sección titulada «Nuevo procesador de Markdown por defecto: Sätteri»](#nuevo-procesador-de-markdown-por-defecto-sätteri)
[Implementación PR: feat: make Sätteri the default Markdown pipeline (#16966)](https://github.com/withastro/astro/pull/16966)

Astro ahora renderiza tus archivos `.md` y `.mdx` con [Sätteri](https://satteri.bruits.org/), su pipeline nativo de Markdown, en lugar del pipeline de remark/rehype. Como resultado, `@astrojs/markdown-remark` ya no se instala por defecto.
#### ¿Qué debo hacer? <a id="qué-debo-hacer-3"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-3)

Si no usas plugins de remark o rehype, no necesitas hacer nada. Tu Markdown y MDX ahora serán renderizados por Sätteri, que aplica GitHub-Flavored Markdown y SmartyPants igual que antes.
Si dependes de plugins de remark y rehype, puedes portarlos a [plugins MDAST o HAST de Sätteri](https://satteri.bruits.org/docs/plugins/). Si dependes de plugins de recma, o si aún no estás listo o no puedes portar tus plugins de remark y rehype, puedes [mantenerte en el pipeline de `unified()` (EN)](/es/guides/markdown-content/#setting-up-a-markdown-processor).
Para seguir usando plugins de unified:
1. Instala `@astrojs/markdown-remark`:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install @astrojs/markdown-remark ``
	

	
	
		Ventana de terminal`` pnpm add @astrojs/markdown-remark ``
	

	
	
		Ventana de terminal`` yarn add @astrojs/markdown-remark ``
2. Establece [`unified()` como tu procesador de Markdown (EN)](/es/guides/markdown-content/#setting-up-a-markdown-processor):

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { unified } from '@astrojs/markdown-remark';
export default defineConfig({  markdown: {    processor: unified(),  },});
```

Las opciones obsoletas `markdown.remarkPlugins`, `markdown.rehypePlugins` y `markdown.remarkRehype` siguen funcionando, pero ahora también requieren que `@astrojs/markdown-remark` esté instalado.
### Nuevo manejo de espacios en blanco por defecto: `` compressHTML: 'jsx' `` <a id="nuevo-manejo-de-espacios-en-blanco-por-defecto-compresshtml-jsx"></a>
[Sección titulada «Nuevo manejo de espacios en blanco por defecto: compressHTML: 'jsx'»](#nuevo-manejo-de-espacios-en-blanco-por-defecto-compresshtml-jsx)
[Implementación PR: feat: make jsx whitespace handling the default (#16965)](https://github.com/withastro/astro/pull/16965)

En Astro v6.x, el manejo de espacios en blanco usaba por defecto una compresión que tenía en cuenta las reglas de HTML. Esto significa que Astro conservaba un solo espacio entre elementos en línea, [siguiendo las reglas de HTML](https://developer.mozilla.org/es/docs/Web/CSS/Guides/Text/Whitespace#%C2%BFhtml_ignora_en_gran_medida_los_espacios_en_blanco).
En Astro v7.0, el valor por defecto de [`compressHTML` (EN)](/es/reference/configuration-reference/#compresshtml) ha cambiado de `true` a `'jsx'`. Ahora, Astro elimina los espacios en blanco de tu HTML usando las reglas de JSX por defecto, igual que lo hacen frameworks como React.
El siguiente ejemplo se renderizaría como `helloworld` en Astro v7.0, en lugar de `` hello world `` en Astro v6.x:
*src/components/Example.astro*

```text
<span>hello</span><em>world</em>
```

#### ¿Qué debo hacer? <a id="qué-debo-hacer-4"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-4)

Inspecciona visualmente tu sitio web para asegurarte de que los espacios entre elementos se renderizan como esperas. Es posible que no necesites hacer nada más.
Si notas que faltan algunos espacios, identifica los componentes y páginas donde usas [elementos en línea](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level_content). Luego, actualízalos para añadir un espacio explícito entre estos elementos usando `` {" "} ``:
*src/components/Example.astro*

```text
<span>hello</span><em>world</em><span>hello</span>{" "}<em>world</em>
```

Si prefieres mantener el comportamiento anterior, establece `compressHTML` en `true`. También puedes usar `` compressHTML: false `` para conservar todos los espacios en blanco.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  compressHTML: true,});
```

## Obsoleto <a id="obsoleto"></a>
[Sección titulada «Obsoleto»](#obsoleto)

Las siguientes funcionalidades obsoletas ya no son compatibles y ya no están documentadas. Actualiza tu proyecto en consecuencia.
Algunas funcionalidades obsoletas pueden seguir funcionando temporalmente hasta que se eliminen por completo. Otras pueden no tener ningún efecto de forma silenciosa, o lanzar un error que te pida actualizar tu código.
### Obsoleto: `getContainerRenderer()` desde la raíz del paquete de las integraciones <a id="obsoleto-getcontainerrenderer-desde-la-raíz-del-paquete-de-las-integraciones"></a>
[Sección titulada «Obsoleto: getContainerRenderer() desde la raíz del paquete de las integraciones»](#obsoleto-getcontainerrenderer-desde-la-raíz-del-paquete-de-las-integraciones)
[Implementación PR: fix(integrations): Export container renderers from a dedicated export path to fix bundling issues (#17093)](https://github.com/withastro/astro/pull/17093)

En Astro 6.x, el helper [`getContainerRenderer()` (EN)](/es/reference/container-reference/#adding-a-renderer-through-the-container-api) usado con la Container API se importaba desde la raíz del paquete de una integración oficial (p. ej., `@astrojs/react`). Esto podía provocar que los empaquetadores incluyeran exportaciones no relacionadas, solo de tiempo de compilación, desde la raíz del paquete cuando solo se necesitaba la Container API.
Astro 7.0 declara obsoleta la importación de `getContainerRenderer()` desde la raíz del paquete de una integración, en favor de un punto de entrada dedicado `container-renderer`.
#### ¿Qué debo hacer? <a id="qué-debo-hacer-5"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-5)

Actualiza tus importaciones de la Container API para usar el nuevo punto de entrada `container-renderer` de cada integración oficial:
```diff
import { getContainerRenderer } from '@astrojs/react';import { getContainerRenderer } from '@astrojs/react/container-renderer';
```

Este punto de entrada está disponible para `@astrojs/react`, `@astrojs/preact`, `@astrojs/solid-js`, `@astrojs/svelte`, `@astrojs/vue` y `@astrojs/mdx`.
## Eliminado <a id="eliminado"></a>
[Sección titulada «Eliminado»](#eliminado)

Las siguientes funcionalidades se han eliminado por completo del código base y ya no se pueden usar. Es posible que algunas de ellas siguieran funcionando en tu proyecto incluso después de quedar obsoletas. Otras pueden no haber tenido ningún efecto de forma silenciosa.
Los proyectos que aún contengan estas funcionalidades eliminadas no podrán compilarse, y ya no habrá documentación de apoyo que te indique que debes eliminarlas.
### Eliminado: `@astrojs/db` <a id="eliminado-astrojsdb"></a>
[Sección titulada «Eliminado: @astrojs/db»](#eliminado-astrojsdb)

El paquete `@astrojs/db` se ha eliminado en Astro v7.0 y ya no tiene mantenimiento.
#### ¿Qué debo hacer? <a id="qué-debo-hacer-6"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-6)

Elimina `@astrojs/db` de las dependencias de tu proyecto y reemplázalo por una de las siguientes alternativas:
- **SQLite integrado en Node.js**: Node.js ahora incluye un módulo integrado [`node:sqlite`](https://nodejs.org/api/sqlite.html) (disponible desde Node.js v22.5.0). Es una buena opción si usas el adaptador de Node.js y usabas `@astrojs/db` para almacenamiento local en SQLite.
- **[Drizzle ORM](https://orm.drizzle.team/)**: Si usabas `@astrojs/db` por su API de esquemas y consultas basada en Drizzle, puedes usar Drizzle directamente con cualquier base de datos compatible.
- **Otras librerías de bases de datos**: Usa cualquier librería de bases de datos que se adapte a tu plataforma de despliegue (p. ej., [Turso](https://turso.tech/), [PlanetScale](https://planetscale.com/), [Neon](https://neon.tech/)).

### Eliminado: componentes internos expuestos de `astro:transitions` <a id="eliminado-componentes-internos-expuestos-de-astrotransitions"></a>
[Sección titulada «Eliminado: componentes internos expuestos de astro:transitions»](#eliminado-componentes-internos-expuestos-de-astrotransitions)
[Implementación PR: feat: remove deprecated astro:transitions internals (#16725)](https://github.com/withastro/astro/pull/16725)

En Astro 6.x, algunos helpers disponibles en `astro:transitions` y `astro:transitions/client` quedaron obsoletos.
En Astro 7.0, las siguientes APIs ya no se pueden usar en tu proyecto:
- `TRANSITION_BEFORE_PREPARATION`
- `TRANSITION_AFTER_PREPARATION`
- `TRANSITION_BEFORE_SWAP`
- `TRANSITION_AFTER_SWAP`
- `TRANSITION_PAGE_LOAD`
- `isTransitionBeforePreparationEvent()`
- `isTransitionBeforeSwapEvent()`
- `createAnimationScope()`

#### ¿Qué debo hacer? <a id="qué-debo-hacer-7"></a>
[Sección titulada «¿Qué debo hacer?»](#qué-debo-hacer-7)

Elimina cualquier uso de `createAnimationScope()`:
```diff
import { createAnimationScope } from 'astro:transitions';
```

Reemplaza cualquier uso de las demás APIs usando directamente los [nombres de los eventos del ciclo de vida (EN)](/es/reference/modules/astro-transitions/#lifecycle-events):
```diff
import {  TRANSITION_AFTER_SWAP,  isTransitionBeforePreparationEvent,} from 'astro:transitions/client';
console.log(isTransitionBeforePreparationEvent(event));console.log(event.type === 'astro:before-preparation');
console.log(TRANSITION_AFTER_SWAP);console.log('astro:after-swap');
```
Aprende más sobre todas las utilidades disponibles en la [referencia de la API del enrutador de View Transitions (EN)](/es/reference/modules/astro-transitions/).
Upgrade Guides
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)