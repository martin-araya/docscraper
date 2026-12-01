---
title: Referencia de importaciones | Docs
source_url: https://docs.astro.build/es/guides/imports
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.898666Z'
content_hash: e6c4aca1eac6860e584822165288fade9286a64a63ef8b362dd2c4baa8c0e262
breadcrumbs: []
parent: null
order: 108
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.898666+00:00'
---

# Referencia de importaciones <a id="_top"></a>

Astro admite la mayoría de los recursos estáticos sin necesidad de configuración. Puedes usar la declaración `import` en cualquier parte del JavaScript de tu proyecto (incluido el frontmatter de Astro) y Astro incluirá una copia optimizada de ese recurso estático en tu compilación final. `@import` también es compatible dentro de CSS y etiquetas `<style>`.
## Tipos de archivo compatibles <a id="tipos-de-archivo-compatibles"></a>
[Sección titulada «Tipos de archivo compatibles»](#tipos-de-archivo-compatibles)

Astro admite de forma predeterminada los siguientes tipos de archivo:
- Componentes de Astro (`.astro`)
- Markdown (`.md`, `.markdown`, etc.)
- JavaScript (`.js`, `.mjs`)
- TypeScript (`.ts`)
- Paquetes NPM
- JSON (`.json`)
- CSS (`.css`)
- Módulos CSS (`.module.css`)
- Imágenes y recursos (`.svg`, `.jpg`, `.png`, etc.)

Además, puedes ampliar Astro para añadir compatibilidad con diferentes [frameworks de interfaz de usuario](/es/guides/framework-components/) como componentes de React, Svelte y Vue. También puedes instalar la [integración de MDX de Astro (EN)](/es/guides/integrations-guide/mdx/) o la [integración de Markdoc de Astro (EN)](/es/guides/integrations-guide/markdoc/) para usar archivos `.mdx` o `.mdoc` en tu proyecto.
### Archivos en `public/` <a id="archivos-en-public"></a>
[Sección titulada «Archivos en public/»](#archivos-en-public)

Puedes colocar cualquier recurso estático en el [directorio `public/`](/es/basics/project-structure/#public) de tu proyecto, y Astro lo copiará directamente en tu compilación final sin modificarlo. Los archivos de `public/` no son compilados ni empaquetados por Astro, lo que significa que se admite cualquier tipo de archivo.
Puedes hacer referencia a un archivo de `public/` mediante una ruta URL directamente en tus plantillas HTML.
```text
{/* Para enlazar a /public/reports/annual/2024.pdf */}Descarga el <a href="/reports/annual/2024.pdf">estado anual de 2024 en PDF</a>.
{/* Para mostrar /public/assets/cats/ginger.jpg */}<img src="/assets/cats/ginger.jpg" alt="Un gato naranja durmiendo en una cama.">
```

## Declaraciones `import` <a id="declaraciones-import"></a>
[Sección titulada «Declaraciones import»](#declaraciones-import)

Astro usa ESM, la misma sintaxis de [`import`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Statements/import) y [`export`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Statements/export) compatible con el navegador.
### JavaScript <a id="javascript"></a>
[Sección titulada «JavaScript»](#javascript)

```js
import { getUser } from './user.js';
```

JavaScript se puede importar usando la sintaxis normal de ESM `import` y `export`.
### TypeScript <a id="typescript"></a>
[Sección titulada «TypeScript»](#typescript)

```js
import { getUser } from './user';import type { UserType } from './user';
```

Astro incluye soporte integrado con [TypeScript](https://www.typescriptlang.org/). Puedes importar archivos `.ts` y `.tsx` directamente en tu proyecto de Astro, e incluso escribir código TypeScript directamente dentro del [script del componente de Astro](/es/basics/astro-components/#script-de-un-componente) y de cualquier [etiqueta script](/es/guides/client-side-scripts/).
**Astro no realiza ninguna comprobación de tipos por sí mismo.** La comprobación de tipos debe realizarse fuera de Astro, ya sea mediante tu IDE o con un script aparte. Para comprobar los tipos de los archivos de Astro, se proporciona el [comando `` astro check ``](/es/reference/cli-reference/#astro-check).
Lee más sobre la [compatibilidad con TypeScript en Astro](/es/guides/typescript/).
### Paquetes NPM <a id="paquetes-npm"></a>
[Sección titulada «Paquetes NPM»](#paquetes-npm)

Si has instalado un paquete NPM, puedes importarlo en Astro.
```text
---import { Icon } from 'astro-icon';---
```

Si un paquete fue publicado usando un formato heredado, Astro intentará convertirlo a ESM para que las declaraciones `import` funcionen. En algunos casos, es posible que debas ajustar tu [configuración de `vite` (EN)](/es/reference/configuration-reference/#vite) para que funcione.
### JSON <a id="json"></a>
[Sección titulada «JSON»](#json)

```js
// Carga el objeto JSON mediante la exportación por defectoimport json from './data.json';
```

Astro admite la importación de archivos JSON directamente en tu aplicación. Los archivos importados devuelven el objeto JSON completo en la importación por defecto.
### CSS <a id="css"></a>
[Sección titulada «CSS»](#css)

```js
// Carga e inyecta 'style.css' en la páginaimport './style.css';
```

Astro admite la importación de archivos CSS directamente en tu aplicación. Los estilos importados no exponen ninguna exportación, pero importar uno añadirá automáticamente esos estilos a la página. Esto funciona con todos los archivos CSS de forma predeterminada, y puede admitir lenguajes que compilan a CSS, como Sass y Less, mediante plugins.
Lee más sobre casos de uso avanzados de importación de CSS, como una referencia directa por URL a un archivo CSS o la importación de CSS como una cadena de texto, en la [guía de estilos](/es/guides/styling/#avanzado).
### Módulos CSS <a id="módulos-css"></a>
[Sección titulada «Módulos CSS»](#módulos-css)

```text
---// 1. Convierte los nombres de clase de './style.module.css' en valores únicos con alcance local.// 2. Devuelve un objeto que asigna los nombres de clase originales a su valor final con alcance local.import styles from './style.module.css';---
{/* Este ejemplo usa Astro, pero puedes usar módulos CSS con cualquier framework. */}<div class={styles.error}>Tu mensaje de error</div>
```

Astro admite módulos CSS usando la convención de nombres `[name].module.css`. Como cualquier archivo CSS, importar uno aplicará automáticamente ese CSS a la página. Sin embargo, los módulos CSS exportan por defecto un objeto especial `styles` que asigna tus nombres de clase originales a identificadores únicos.
Los módulos CSS te ayudan a aplicar ámbito y aislamiento a los componentes en el frontend mediante nombres de clase generados de forma única para tus hojas de estilo.
### Otros recursos <a id="otros-recursos"></a>
[Sección titulada «Otros recursos»](#otros-recursos)

```text
---// Devuelve un objeto con `src` y otras propiedadesimport imgReference from './image.png';import svgReference from './image.svg';---
{/* El HTML o los componentes de frameworks de UI usan esto para renderizar la imagen */}<img src={imgReference.src} alt="descripción de la imagen" />
{/* Los componentes `<Image />` y `<Picture />` de Astro acceden a `src` por defecto */}<Image src={imgReference} alt="descripción de la imagen">
```

Todos los demás recursos no mencionados explícitamente anteriormente pueden importarse mediante `import` de ESM y devolverán una referencia URL al recurso compilado final (p. ej., `/_astro/my-video.C7vXpQtF.mp4`) en lugar de un objeto.
Esto puede ser útil para hacer referencia a recursos que no son JS mediante URL, como crear un elemento de video con un atributo `src` que apunte a ese recurso.
También puede ser útil colocar imágenes y otros recursos en la carpeta `public/`, como se explica en la [página de estructura del proyecto](/es/basics/project-structure/#public).
Lee más sobre cómo añadir parámetros de importación de Vite (p. ej., `?url`, `?raw`) en la [guía de Vite sobre el manejo de recursos estáticos](https://es.vite.dev/guide/assets).
## Alias <a id="alias"></a>
[Sección titulada «Alias»](#alias)

Un **alias** es una forma de crear atajos para tus importaciones.
Los alias pueden mejorar la experiencia de desarrollo en proyectos con muchos directorios o importaciones relativas.
*src/pages/about/company.astro*

```text
---import Button from '../../components/controls/Button.astro';import logoUrl from '../../assets/logo.png?url';---
```

En este ejemplo, un desarrollador tendría que entender la relación de árbol entre `src/pages/about/company.astro`, `src/components/controls/Button.astro` y `src/assets/logo.png`. Además, si el archivo `company.astro` se moviera, estas importaciones también tendrían que actualizarse.
Puedes añadir alias de importación en `tsconfig.json`.
*tsconfig.json*

```json
{  "compilerOptions": {    "paths": {      "@components/*": ["./src/components/*"],      "@assets/*": ["./src/assets/*"]    }  }}
```

El servidor de desarrollo se reiniciará automáticamente tras este cambio de configuración. Ahora puedes importar usando los alias en cualquier parte de tu proyecto:
*src/pages/about/company.astro*

```text
---import Button from '@components/controls/Button.astro';import logoUrl from '@assets/logo.png?url';---
```

## `import.meta.glob()` <a id="importmetaglob"></a>
[Sección titulada «import.meta.glob()»](#importmetaglob)

[`import.meta.glob()` de Vite](https://es.vite.dev/guide/features#glob-import) es una forma de importar muchos archivos a la vez usando patrones glob para encontrar rutas de archivo coincidentes.
`import.meta.glob()` recibe como parámetro un [patrón glob](#patrones-glob) relativo que coincide con los archivos locales que quieres importar. Devuelve un array con las exportaciones de cada archivo coincidente. Para cargar todos los módulos coincidentes de antemano, pasa `` { eager: true } `` como segundo argumento:
*src/components/my-component.astro*

```text
---// importa todos los archivos que terminan en `.md` en `./src/pages/post/`const matches = import.meta.glob("../pages/post/*.md", { eager: true });const posts = Object.values(matches);---
<!-- Renderiza un <article> para las primeras 5 publicaciones del blog --><div>  {    posts.slice(0, 5).map((post: any) => (      <article>        <h2>{post.frontmatter.title}</h2>        <p>{post.frontmatter.description}</p>        <a href={post.url}>Leer más</a>      </article>    ))  }</div>
```

Los componentes de Astro importados con `import.meta.glob` son del tipo [`AstroInstance`](#archivos-astro). Puedes renderizar cada instancia de componente usando su propiedad `default`:
*src/pages/component-library.astro*

```text
---import type { AstroInstance } from "astro";
// importa todos los archivos que terminan en `.astro` en `./src/components/`const components: AstroInstance[] = Object.values(  import.meta.glob("../components/*.astro", { eager: true }),);---
{/* Mostrar todos nuestros componentes */}{  components.map((component) => (    <div>      <component.default size={24} />    </div>  ))}
```

### Valores admitidos <a id="valores-admitidos"></a>
[Sección titulada «Valores admitidos»](#valores-admitidos)

La función `import.meta.glob()` de Vite solo admite literales de cadena de texto estáticos. No admite variables dinámicas ni interpolación de cadenas.
Una solución común es importar un conjunto más amplio de archivos que incluya todos los que necesitas y luego filtrarlos:
*src/components/featured.astro*

```text
---const { postSlug } = Astro.props;const pathToMyFeaturedPost = `src/pages/blog/${postSlug}.md`;
const posts = Object.values(  import.meta.glob("../pages/blog/*.md", { eager: true }),);const myFeaturedPost: any = posts.find((post: any) =>  post.file.includes(pathToMyFeaturedPost),);---
<p>  ¡Échale un vistazo a mi publicación favorita, <a href={myFeaturedPost.url}    >{myFeaturedPost.frontmatter.title}</a  >!</p>
```

### Utilidades de tipos de importación <a id="utilidades-de-tipos-de-importación"></a>
[Sección titulada «Utilidades de tipos de importación»](#utilidades-de-tipos-de-importación)

#### Archivos Markdown <a id="archivos-markdown"></a>
[Sección titulada «Archivos Markdown»](#archivos-markdown)

Los archivos Markdown cargados con `import.meta.glob()` devuelven la siguiente interfaz `MarkdownInstance`:
```ts
export interface MarkdownInstance<T extends Record<string, any>> {  /* Cualquier dato especificado en el frontmatter YAML/TOML de este archivo */  frontmatter: T;  /* La ruta absoluta de este archivo */  file: string;  /* La ruta renderizada de este archivo */  url: string | undefined;  /* Componente de Astro que renderiza el contenido de este archivo */  Content: AstroComponentFactory;  /** (Solo Markdown) Contenido Markdown sin procesar, excluyendo el HTML del layout y el frontmatter YAML/TOML */  rawContent(): string;  /** (Solo Markdown) Archivo Markdown compilado a HTML, excluyendo el HTML del layout */  compiledContent(): string;  /* Función que devuelve un array de los elementos h1...h6 de este archivo */  getHeadings(): Promise<{ depth: number; slug: string; text: string }[]>;  default: AstroComponentFactory;}
```

Opcionalmente, puedes proporcionar un tipo para la variable `frontmatter` usando un genérico de TypeScript.
```text
---import type { MarkdownInstance } from 'astro';interface Frontmatter {    title: string;    description?: string;}
const posts = Object.values(import.meta.glob<MarkdownInstance<Frontmatter>>('./posts/**/*.md', { eager: true }));---
<ul>  {posts.map(post => <li>{post.frontmatter.title}</li>)}</ul>
```

#### Archivos Astro <a id="archivos-astro"></a>
[Sección titulada «Archivos Astro»](#archivos-astro)

Los archivos de Astro tienen la siguiente interfaz:
```ts
export interface AstroInstance {  /* La ruta de este archivo */  file: string;  /* La URL de este archivo (si está en el directorio pages) */  url: string | undefined;  default: AstroComponentFactory;}
```

#### Otros archivos <a id="otros-archivos"></a>
[Sección titulada «Otros archivos»](#otros-archivos)

Otros archivos pueden tener interfaces diferentes, pero `import.meta.glob()` acepta un genérico de TypeScript si sabes exactamente qué contiene un tipo de archivo no reconocido.
```ts
---interface CustomDataFile {  default: Record<string, any>;}const data = import.meta.glob<CustomDataFile>('../data/**/*.js');---
```

### Patrones glob <a id="patrones-glob"></a>
[Sección titulada «Patrones glob»](#patrones-glob)

Un patrón glob es una ruta de archivo que admite caracteres comodín especiales. Se usa para hacer referencia a varios archivos de tu proyecto a la vez.
Por ejemplo, el patrón glob `./pages/**/*.{md,mdx}` comienza en el subdirectorio pages, recorre todos sus subdirectorios (`/**`) y coincide con cualquier nombre de archivo (`/*`) que termine en `.md` o `.mdx` (`.{md,mdx}`).
#### Patrones glob en Astro <a id="patrones-glob-en-astro"></a>
[Sección titulada «Patrones glob en Astro»](#patrones-glob-en-astro)

Para usar con `import.meta.glob()`, el patrón glob debe ser un literal de cadena de texto y no puede contener variables.
Además, los patrones glob deben comenzar con uno de los siguientes:
- `./` (para comenzar en el directorio actual)
- `../` (para comenzar en el directorio padre)
- `/` (para comenzar en la raíz del proyecto)

[Lee más sobre la sintaxis de los patrones glob](https://github.com/micromatch/picomatch#globbing-features).
### `import.meta.glob()` vs `getCollection()` <a id="importmetaglob-vs-getcollection"></a>
[Sección titulada «import.meta.glob() vs getCollection()»](#importmetaglob-vs-getcollection)

Las [colecciones de contenido (EN)](/es/guides/content-collections/) proporcionan [APIs eficientes y centradas en el contenido (EN)](/es/reference/modules/astro-content/) para cargar varios archivos en lugar de `import.meta.glob()`. Usa `getCollection()` y `getLiveCollection()` para consultar tus colecciones y obtener entradas de contenido.
## WASM <a id="wasm"></a>
[Sección titulada «WASM»](#wasm)

```js
// Carga e inicializa el archivo WASM solicitadoconst wasm = await WebAssembly.instantiateStreaming(fetch('/example.wasm'));
```

Astro admite la carga de archivos WASM directamente en tu aplicación usando la API [`WebAssembly`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WebAssembly) del navegador.
## Módulos integrados de Node <a id="módulos-integrados-de-node"></a>
[Sección titulada «Módulos integrados de Node»](#módulos-integrados-de-node)

Astro admite los módulos integrados de Node.js, con algunas limitaciones, usando el prefijo `node:` de las versiones más recientes de Node. Puede haber diferencias entre el entorno de desarrollo y producción, y algunas funcionalidades pueden ser incompatibles con el renderizado bajo demanda. Algunos [adaptadores](/es/guides/on-demand-rendering/) también pueden ser incompatibles con estos módulos integrados o requerir configuración para admitir un subconjunto (p. ej., [Cloudflare Workers (EN)](/es/guides/integrations-guide/cloudflare/) o [Deno](https://github.com/denoland/deno-astro-adapter)).
El siguiente ejemplo importa el módulo `util` de Node para analizar un tipo de medio (MIME):
*src/components/MyComponent.astro*

```text
---// Ejemplo: importar el módulo integrado "util" de Node.jsimport util from 'node:util';
export interface Props {  mimeType: string,}
const mime = new util.MIMEType(Astro.props.mimeType)---
<span>Tipo: {mime.type}</span><span>Subtipo: {mime.subtype}</span>
```

## Ampliar la compatibilidad con tipos de archivo <a id="ampliar-la-compatibilidad-con-tipos-de-archivo"></a>
[Sección titulada «Ampliar la compatibilidad con tipos de archivo»](#ampliar-la-compatibilidad-con-tipos-de-archivo)

Con **Vite** y plugins compatibles de **Rollup**, puedes importar tipos de archivo que Astro no admite de forma nativa. Descubre dónde encontrar los plugins que necesitas en la sección [Buscar plugins](https://es.vite.dev/guide/using-plugins#finding-plugins) de la documentación de Vite.
![](/houston_chef.webp)
**Receta relacionada:**
[
					Instalar un plugin de Vite o Rollup 
				](/es/recipes/add-yaml-support/)
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)