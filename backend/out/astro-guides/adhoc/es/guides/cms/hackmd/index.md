---
title: HackMD y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/hackmd
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.001192Z'
content_hash: e750046f2391c750c280d8dcaee61ab90823ff6093a8af68653923a8fc670677
breadcrumbs: []
parent: null
order: 36
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.001192+00:00'
---

# HackMD y Astro <a id="_top"></a>

[HackMD](https://hackmd.io/) es un editor de Markdown colaborativo y una plataforma de publicación. Puedes usar su API para gestionar tu contenido en HackMD y mostrarlo en tu proyecto de Astro.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

Esta guía utiliza el cliente oficial [`@hackmd/api`](https://github.com/hackmdio/api-client) para obtener tus notas y [`markdown-it`](https://github.com/markdown-it/markdown-it) para renderizar el contenido Markdown.
### Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para empezar, necesitarás lo siguiente:
1. **Un proyecto de Astro** - Si aún no tienes un proyecto de Astro, la [guía de instalación](/es/install-and-setup/) te ayudará a ponerte en marcha.
2. **Una cuenta de HackMD** - Puedes [registrarte gratis](https://hackmd.io/join).
3. **Un token de acceso de HackMD** - Crea uno desde la sección API de tu [configuración de HackMD](https://hackmd.io/settings#api).
4. **Al menos una nota con permiso de lectura pública** - Establece el permiso de lectura de la nota en **Everyone** para que el ejemplo pueda publicarla de forma segura en tu sitio.

### Configuración de credenciales <a id="configuración-de-credenciales"></a>
[Sección titulada «Configuración de credenciales»](#configuración-de-credenciales)

Crea un archivo `.env` en la raíz de tu proyecto y agrega tu token de acceso de HackMD:
*.env*

```ini
HACKMD_API_ACCESS_TOKEN=<YOUR_ACCESS_TOKEN>
```

No antepongas `PUBLIC_` a esta variable. Así el token queda disponible solo para tu código en el servidor y Astro no lo expone al navegador.
Lee más sobre las [variables de entorno](/es/guides/environment-variables/) y los archivos `.env` en Astro.
### Instalación de dependencias <a id="instalación-de-dependencias"></a>
[Sección titulada «Instalación de dependencias»](#instalación-de-dependencias)

Instala el cliente de la API de HackMD y el renderizador de Markdown:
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
npm install @hackmd/api markdown-it
```

*Ventana de terminal*

```shell
pnpm add @hackmd/api markdown-it
```

*Ventana de terminal*

```shell
yarn add @hackmd/api markdown-it
```

### Configuración de HackMD <a id="configuración-de-hackmd"></a>
[Sección titulada «Configuración de HackMD»](#configuración-de-hackmd)

Crea un archivo `hackmd.ts` en un nuevo directorio `src/lib/`. Este archivo inicializa el cliente de la API, renderiza Markdown y crea un identificador apto para URL para cada nota:
*src/lib/hackmd.ts*

```ts
import { API } from '@hackmd/api';import MarkdownIt from 'markdown-it';
export const client = new API(import.meta.env.HACKMD_API_ACCESS_TOKEN);
const md = new MarkdownIt({  html: false,  linkify: true,  typographer: true,});
export function renderMarkdown(content: string) {  return md.render(content);}
export function getNoteSlug(note: { permalink: string | null; shortId: string }) {  return note.permalink ?? note.shortId;}
```

La opción `` html: false `` evita que el HTML sin procesar de una nota se pase directamente a tu página generada. El Markdown estándar se sigue renderizando como HTML.
Tu proyecto usará los siguientes archivos:
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - **hackmd.ts**
  - 

> **Directoriopages/**

    - **index.astro**
    - 

> **Directorionotes/**

      - **\[slug\].astro**
- **.env**
- astro.config.mjs
- package.json

## Creando un blog con Astro y HackMD <a id="creando-un-blog-con-astro-y-hackmd"></a>
[Sección titulada «Creando un blog con Astro y HackMD»](#creando-un-blog-con-astro-y-hackmd)

Este ejemplo crea un índice de notas de lectura pública y una página generada estáticamente para cada nota.
### Mostrando una lista de notas <a id="mostrando-una-lista-de-notas"></a>
[Sección titulada «Mostrando una lista de notas»](#mostrando-una-lista-de-notas)

Usa `getNoteList()` en `src/pages/index.astro` para obtener tus notas. Filtra los resultados para que solo se incluyan en el sitio público las notas con el permiso de lectura `guest`:
*src/pages/index.astro*

```text
---import { client, getNoteSlug } from '../lib/hackmd';
const notes = await client.getNoteList();const publicNotes = notes.filter((note) => note.readPermission === 'guest');---
<!doctype html><html lang="es">  <head>    <meta charset="UTF-8" />    <meta name="viewport" content="width=device-width" />    <title>Astro + HackMD</title>  </head>  <body>    <main>      <h1>Mis notas de HackMD</h1>      <ul>        {          publicNotes.map((note) => (            <li>              <a href={`/notes/${getNoteSlug(note)}/`}>{note.title}</a>            </li>          ))        }      </ul>    </main>  </body></html>
```

### Generando páginas de notas <a id="generando-páginas-de-notas"></a>
[Sección titulada «Generando páginas de notas»](#generando-páginas-de-notas)

Crea `src/pages/notes/[slug].astro` para generar una página estática por cada nota pública. La lista de notas proporciona la ruta y el ID de la nota, y luego `getNote()` obtiene el contenido Markdown completo de esa página:
*src/pages/notes/\[slug\].astro*

```text
---import { client, getNoteSlug, renderMarkdown } from '../../lib/hackmd';
export async function getStaticPaths() {  const notes = await client.getNoteList();
  return notes    .filter((note) => note.readPermission === 'guest')    .map((note) => ({      params: { slug: getNoteSlug(note) },      props: { noteId: note.id },    }));}
interface Props {  noteId: string;}
const { noteId } = Astro.props;const note = await client.getNote(noteId);const content = renderMarkdown(note.content);---
<!doctype html><html lang="es">  <head>    <meta charset="UTF-8" />    <meta name="viewport" content="width=device-width" />    <title>{note.title}</title>  </head>  <body>    <main>      <article>        <Fragment set:html={content} />      </article>    </main>  </body></html>
```

### Compatibilidad con más sintaxis de HackMD <a id="compatibilidad-con-más-sintaxis-de-hackmd"></a>
[Sección titulada «Compatibilidad con más sintaxis de HackMD»](#compatibilidad-con-más-sintaxis-de-hackmd)

HackMD usa `markdown-it` con extensiones para funciones como listas de tareas, notas al pie, contenedores y una tabla de contenidos. La configuración mínima anterior maneja Markdown estándar. Instala solo los [plugins de `markdown-it`](https://www.npmjs.com/search?q=keywords%3Amarkdown-it-plugin) que requieran tus notas.
### Publicando tu sitio <a id="publicando-tu-sitio"></a>
[Sección titulada «Publicando tu sitio»](#publicando-tu-sitio)

Para desplegar tu sitio web, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones de tu proveedor de alojamiento preferido.
Si tu proyecto usa el modo estático predeterminado de Astro, debes ejecutar una nueva compilación para publicar los cambios realizados en HackMD. Si tu proveedor de alojamiento lo admite, puedes usar su función de webhook para activar automáticamente una nueva compilación cuando HackMD envíe un [evento de webhook](https://hackmd.io/@docs/webhooks-events).
## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Documentación de la API de HackMD](https://hackmd.io/@docs/developer-portal)
- [Documentación de OpenAPI de HackMD](https://api.hackmd.io/v1/docs)

## Recursos de la Comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la Comunidad»](#recursos-de-la-comunidad)

- [`daily-oops`](https://github.com/Yukaii/daily-oops) - Un blog que usa HackMD como su CMS
- [`astro-hackmd`](https://github.com/EastSun5566/astro-hackmd) - Un sitio mínimo de Astro que usa HackMD como su CMS

## Más guías de CMS

### Socios de CMS destacados

- 
- 
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)

- Git-based CMS built for speed, security, and zero headaches.
### Todas las guías de CMS

- 
- 
	
			![](/logos/apostrophecms.svg)

### [
				ApostropheCMS
			](/es/guides/cms/apostrophecms/)
- 
- 
		
	
			![](/logos/builderio.svg)

### [
				Builder.io
			](/es/guides/cms/builderio/)
- 
- 
		
	
			![](/logos/buttercms.svg)

### [
				ButterCMS
			](/es/guides/cms/buttercms/)
- 
- 
		
	
			![](/logos/caisy.svg)

### [
				Caisy
			](/es/guides/cms/caisy/)
- 
- 
		
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)
- 
- 
		
	
			![](/logos/contentful.svg)

### [
				Contentful
			](/es/guides/cms/contentful/)
- 
- 
		
	
			![](/logos/cosmic.svg)

### [
				Cosmic
			](/es/guides/cms/cosmic/)
- 
- 
		
	
			![](/logos/craft-cms.svg)

### [
				Craft CMS
			](/es/guides/cms/craft-cms/)
- 
- 
		
	
			![](/logos/craft-cross-cms.svg)

### [
				Craft Cross CMS
			](/es/guides/cms/craft-cross-cms/)
- 
- 
		
	
			![](/logos/crystallize.svg)

### [
				Crystallize
			](/es/guides/cms/crystallize/)
- 
- 
		
	
			![](/logos/datocms.svg)

### [
				DatoCMS
			](/es/guides/cms/datocms/)
- 
- 
		
	
			![](/logos/decap-cms.svg)

### [
				Decap CMS
			](/es/guides/cms/decap-cms/)
- 
- 
		
	
			![](/logos/directus.svg)

### [
				Directus
			](/es/guides/cms/directus/)
- 
- 
		
	
			![](/logos/drupal.svg)

### [
				Drupal
			](/es/guides/cms/drupal/)
- 
- 
		
	
			![](/logos/emdash.svg)

### [
				EmDash
			](/es/guides/cms/emdash/)
- 
- 
		
	
			![](/logos/flotiq.svg)

### [
				Flotiq
			](/es/guides/cms/flotiq/)
- 
- 
		
	
			![](/logos/frontmatter-cms.svg)

### [
				Front Matter CMS
			](/es/guides/cms/frontmatter-cms/)
- 
- 
		
	
			![](/logos/ghost.png)

### [
				Ghost
			](/es/guides/cms/ghost/)
- 
- 
		
	
			![](/logos/gitcms.svg)

### [
				GitCMS
			](/es/guides/cms/gitcms/)
- 
- 
		
	
			![](/logos/hackmd.svg)

### [
				HackMD
			](/es/guides/cms/hackmd/)
- 
- 
		
	
			![](/logos/hashnode.png)

### [
				Hashnode
			](/es/guides/cms/hashnode/)
- 
- 
		
	
			![](/logos/hygraph.svg)

### [
				Hygraph
			](/es/guides/cms/hygraph/)
- 
- 
		
	
			![](/logos/jekyllpad.svg)

### [
				JekyllPad
			](/es/guides/cms/jekyllpad/)
- 
- 
		
	
			![](/logos/keystatic.svg)

### [
				Keystatic
			](/es/guides/cms/keystatic/)
- 
- 
		
	
			![](/logos/keystonejs.svg)

### [
				KeystoneJS
			](/es/guides/cms/keystonejs/)
- 
- 
		
	
			![](/logos/kontent-ai.svg)

### [
				Kontent.ai
			](/es/guides/cms/kontent-ai/)
- 
- 
		
	
			![](/logos/microcms.svg)

### [
				microCMS
			](/es/guides/cms/microcms/)
- 
- 
		
	
			![](/logos/optimizely.svg)

### [
				Optimizely CMS
			](/es/guides/cms/optimizely/)
- 
- 
		
	
			![](/logos/pages-cms.svg)

### [
				Pages CMS
			](/es/guides/cms/pages-cms/)
- 
- 
		
	
			![](/logos/payload.svg)

### [
				Payload CMS
			](/es/guides/cms/payload/)
- 
- 
		
	
			![](/logos/preprcms.svg)

### [
				Prepr CMS
			](/es/guides/cms/preprcms/)
- 
- 
		
	
			![](/logos/prismic.svg)

### [
				Prismic
			](/es/guides/cms/prismic/)
- 
- 
		
	
			![](/logos/sanity.svg)

### [
				Sanity
			](/es/guides/cms/sanity/)
- 
- 
		
	
			![](/logos/sitecore.svg)

### [
				Sitecore XM
			](/es/guides/cms/sitecore/)
- 
- 
		
	
			![](/logos/sitepins.svg)

### [
				Sitepins
			](/es/guides/cms/sitepins/)
- 
- 
		
	
			![](/logos/spinal.svg)

### [
				Spinal
			](/es/guides/cms/spinal/)
- 
- 
		
	
			![](/logos/statamic.svg)

### [
				Statamic
			](/es/guides/cms/statamic/)
- 
- 
		
	
			![](/logos/storyblok.svg)

### [
				Storyblok
			](/es/guides/cms/storyblok/)
- 
- 
		
	
			![](/logos/strapi.svg)

### [
				Strapi
			](/es/guides/cms/strapi/)
- 
- 
		
	
			![](/logos/studiocms.svg)

### [
				StudioCMS
			](/es/guides/cms/studiocms/)
- 
- 
		
	
			![](/logos/tina-cms.svg)

### [
				TinaCMS
			](/es/guides/cms/tina-cms/)
- 
- 
		
	
			![](/logos/umbraco.svg)

### [
				Umbraco
			](/es/guides/cms/umbraco/)
- 
- 
		
	
			![](/logos/vault-cms.svg)

### [
				Vault CMS
			](/es/guides/cms/vault-cms/)
- 
- 
		
	
			![](/logos/wordpress.svg)

### [
				WordPress
			](/es/guides/cms/wordpress/)
- 
- 
		
	
			![](/logos/zero.svg)

### [
				Zero
			](/es/guides/cms/zero/)
Recipes
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)