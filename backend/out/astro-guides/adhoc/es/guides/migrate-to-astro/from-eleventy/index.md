---
title: Migrando desde Eleventy | Docs
source_url: https://docs.astro.build/es/guides/migrate-to-astro/from-eleventy
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:34.737960Z'
content_hash: 1e900516ae30b67680d1a73038b4f8571d5e1be0c055fff84c9b273c82535a6f
breadcrumbs: []
parent: null
order: 139
license: null
source_type: file
extracted_at: '2026-11-30T21:39:34.737960+00:00'
---

# Migrando desde Eleventy <a id="_top"></a>

[Eleventy](https://11ty.dev) es un generador de sitios estáticos de código abierto que funciona con múltiples lenguajes de plantillas.
## Similitudes clave entre Eleventy (11ty) y Astro <a id="similitudes-clave-entre-eleventy-11ty-y-astro"></a>
[Sección titulada «Similitudes clave entre Eleventy (11ty) y Astro»](#similitudes-clave-entre-eleventy-11ty-y-astro)

Eleventy (11ty) y Astro comparten algunas similitudes que te ayudarán a migrar tu proyecto:
- Tanto Astro como Eleventy son generadores de sitios modernos basados en JavaScript (Jamstack).
- Tanto Astro como Eleventy te permiten usar un [CMS headless, APIs o archivos Markdown para los datos](/es/guides/data-fetching/). Puedes continuar usando tu sistema preferido de creación de contenido y podrás conservar tu contenido existente.

## Diferencias clave entre Eleventy (11ty) y Astro <a id="diferencias-clave-entre-eleventy-11ty-y-astro"></a>
[Sección titulada «Diferencias clave entre Eleventy (11ty) y Astro»](#diferencias-clave-entre-eleventy-11ty-y-astro)

Cuando reconstruyas tu sitio de Eleventy (11ty) en Astro, notarás algunas diferencias importantes:
- Eleventy admite una variedad de lenguajes de plantillas. Astro admite [la inclusión de componentes de varios frameworks populares de JS (por ejemplo, React, Svelte, Vue, Solid)](/es/guides/framework-components/), pero utiliza [layouts, páginas y componentes de Astro](/es/basics/astro-components/) para la mayoría de las plantillas de página.
- Astro utiliza un [directorio `src/`](/es/basics/project-structure/#src) para todos los archivos, incluidos los metadatos del sitio, que están disponibles para consultar y procesar durante la compilación del sitio. Dentro de este hay una [carpeta especial `src/pages/` para el enrutamiento basado en archivos](/es/basics/astro-pages/).
- Astro utiliza una [carpeta `public/` para recursos estáticos](/es/basics/project-structure/#public) que no necesitan ser procesados ni transformados durante la compilación.
- En Eleventy, el empaquetado de CSS, JavaScript y otros recursos debe configurarse manualmente. [Astro se encarga de esto por ti de forma predeterminada](/es/concepts/why-astro/#f%C3%A1cil-de-usar).

## Cambia de Eleventy a Astro <a id="cambia-de-eleventy-a-astro"></a>
[Sección titulada «Cambia de Eleventy a Astro»](#cambia-de-eleventy-a-astro)

Para convertir un blog de Eleventy a Astro, comienza con nuestra plantilla inicial de tema de blog, o explora más temas de blog de la comunidad en nuestro [escaparate de temas](https://astro.build/themes/).
Puedes pasar un argumento `--template` al comando `` create astro `` para iniciar un nuevo proyecto de Astro con una de nuestras plantillas oficiales de inicio. O puedes [iniciar un nuevo proyecto desde cualquier repositorio existente de Astro en GitHub](/es/install-and-setup/#instala-desde-el-asistente-cli).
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
npm create astro@latest -- --template blog
```

*Ventana de terminal*

```shell
pnpm create astro@latest --template blog
```

*Ventana de terminal*

```shell
yarn create astro --template blog
```

Trae tus archivos Markdown existentes (o MDX, con nuestra integración opcional) como contenido para [crear páginas Markdown o MDX (EN)](/es/guides/markdown-content/).
Tu proyecto de Eleventy te permitía usar una variedad de lenguajes de plantillas para construir tu sitio. En un proyecto de Astro, la creación de plantillas de página se realizará principalmente con componentes de Astro, que pueden usarse como elementos de interfaz de usuario, layouts e incluso páginas completas. Quizás quieras explorar la [sintaxis de componentes de Astro](/es/basics/astro-components/) para ver cómo crear plantillas en Astro usando componentes.
Para convertir otros tipos de sitios, como un portafolio o un sitio de documentación, consulta más plantillas oficiales de inicio en [astro.new](https://astro.new). Encontrarás un enlace al repositorio de GitHub de cada proyecto, así como enlaces de un solo clic para abrir un proyecto en funcionamiento en los entornos de desarrollo en línea StackBlitz y CodeSandbox.
## Recursos de la Comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la Comunidad»](#recursos-de-la-comunidad)

		[
			Este sitio ahora está construido con Astro
		](https://aqandrew.com/blog/now-built-with-astro/)
		Por qué cambié desde Eleventy.
	

		[
			Reescritura del sitio web: 2025
		](https://www.welchcanavan.com/posts/site-rewrite-2025/)
		
	

## Más guías de migración

- 
- 
	
			![](/logos/create-react-app.svg)

### [
				Create React App
			](/es/guides/migrate-to-astro/from-create-react-app/)
- 
- 
		
	
			![](/logos/docusaurus.svg)

### [
				Docusaurus
			](/es/guides/migrate-to-astro/from-docusaurus/)
- 
- 
		
	
			![](/logos/eleventy.svg)

### [
				Eleventy
			](/es/guides/migrate-to-astro/from-eleventy/)
- 
- 
		
	
			![](/logos/gatsby.svg)

### [
				Gatsby
			](/es/guides/migrate-to-astro/from-gatsby/)
- 
- 
		
	
			![](/logos/gitbook.svg)

### [
				GitBook
			](/es/guides/migrate-to-astro/from-gitbook/)
- 
- 
		
	
			![](/logos/gridsome.svg)

### [
				Gridsome
			](/es/guides/migrate-to-astro/from-gridsome/)
- 
- 
		
	
			![](/logos/hugo.svg)

### [
				Hugo
			](/es/guides/migrate-to-astro/from-hugo/)
- 
- 
		
	
			![](/logos/jekyll.png)

### [
				Jekyll
			](/es/guides/migrate-to-astro/from-jekyll/)
- 
- 
		
	
			![](/logos/nextjs.svg)

### [
				Next.js
			](/es/guides/migrate-to-astro/from-nextjs/)
- 
- 
		
	
			![](/logos/nuxtjs.svg)

### [
				NuxtJS
			](/es/guides/migrate-to-astro/from-nuxtjs/)
- 
- 
		
	
			![](/logos/pelican.svg)

### [
				Pelican
			](/es/guides/migrate-to-astro/from-pelican/)
- 
- 
		
	
			![](/logos/sveltekit.svg)

### [
				SvelteKit
			](/es/guides/migrate-to-astro/from-sveltekit/)
- 
- 
		
	
			![](/logos/vuepress.png)

### [
				VuePress
			](/es/guides/migrate-to-astro/from-vuepress/)
- 
- 
		
	
			![](/logos/wordpress.svg)

### [
				WordPress
			](/es/guides/migrate-to-astro/from-wordpress/)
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