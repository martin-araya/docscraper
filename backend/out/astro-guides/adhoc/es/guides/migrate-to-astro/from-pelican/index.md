---
title: Migrando desde Pelican | Docs
source_url: https://docs.astro.build/es/guides/migrate-to-astro/from-pelican
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.089729Z'
content_hash: eec10be8bab1cbb7fa239dcb8c20daa49d997d3ef61e1110371e511e531d46e4
breadcrumbs: []
parent: null
order: 147
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.089729+00:00'
---

# Migrando desde Pelican <a id="_top"></a>

[Pelican](https://getpelican.com) es un generador de sitios estáticos de código abierto construido en Python.
## Similitudes clave entre Pelican y Astro <a id="similitudes-clave-entre-pelican-y-astro"></a>
[Sección titulada «Similitudes clave entre Pelican y Astro»](#similitudes-clave-entre-pelican-y-astro)

Pelican y Astro comparten algunas similitudes que te ayudarán a migrar tu proyecto:
- Tanto Pelican como Astro son generadores de sitios estáticos, ideales para [sitios web orientados al contenido](/es/concepts/why-astro/#orientado-al-contenido) como los blogs.
- Tanto Pelican como Astro tienen soporte integrado para [escribir en Markdown (EN)](/es/guides/markdown-content/), incluidas las propiedades YAML del frontmatter para los metadatos de la página. Sin embargo, Astro tiene muy pocas propiedades de frontmatter reservadas en comparación con Pelican. Aunque muchas de tus propiedades existentes del frontmatter de Pelican no serán “especiales” en Astro, puedes continuar usando tus archivos Markdown y valores del frontmatter existentes.

## Diferencias clave entre Pelican y Astro <a id="diferencias-clave-entre-pelican-y-astro"></a>
[Sección titulada «Diferencias clave entre Pelican y Astro»](#diferencias-clave-entre-pelican-y-astro)

Cuando reconstruyas tu sitio de Pelican en Astro, notarás algunas diferencias importantes:
- Pelican admite escribir contenido en Markdown y reStructuredText (`.rst`). Astro admite [crear páginas a partir de archivos Markdown y MDX (EN)](/es/guides/markdown-content/), pero no admite reStructuredText.
- Pelican utiliza archivos HTML y la sintaxis Jinja para las plantillas. La [sintaxis de Astro](/es/basics/astro-components/) es un superconjunto de HTML similar a JSX. Todo el HTML válido también es válido en la sintaxis de `.astro`.
- Pelican fue diseñado para construir sitios web con abundante contenido como blogs y tiene algunas características integradas para blogs que tendrías que construir tú mismo en Astro. En su lugar, Astro ofrece algunas de estas características incluidas en un [tema oficial de blog](https://github.com/withastro/astro/tree/latest/examples/blog).

## Cambia de Pelican a Astro <a id="cambia-de-pelican-a-astro"></a>
[Sección titulada «Cambia de Pelican a Astro»](#cambia-de-pelican-a-astro)

Para convertir un sitio de documentación de Pelican a Astro, comienza con nuestra [plantilla inicial oficial de tema de documentación Starlight](https://starlight.astro.build), o explora más temas de la comunidad en nuestra [exhibición de temas](https://astro.build/themes/).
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
npm create astro@latest -- --template starlight
```

*Ventana de terminal*

```shell
pnpm create astro@latest --template starlight
```

*Ventana de terminal*

```shell
yarn create astro --template starlight
```

Trae tus archivos de contenido Markdown existentes para [crear páginas Markdown (EN)](/es/guides/markdown-content/). Aún puedes aprovechar el [enrutamiento basado en archivos](/es/guides/routing/) copiando estos documentos desde la carpeta `content/` de Pelican hacia `src/pages/` en Astro. Quizás desees leer sobre la [estructura de proyectos de Astro](/es/basics/project-structure/) para aprender dónde deben ubicarse los archivos.
Es posible que Pelican haya manejado gran parte de la plantilla y los metadatos de tu sitio por ti. Quizás desees leer sobre [cómo construir plantillas de Astro como contenedores de páginas Markdown](/es/basics/layouts/#plantillas-de-markdown) para ver cómo gestionar las plantillas tú mismo en Astro, incluido el `<head>` de tu página.
Al igual que Pelican, Astro tiene muchos plugins que extienden su funcionalidad. Explora la [lista oficial de integraciones](/es/guides/integrations/) para agregar características como soporte para MDX, y encuentra cientos más de integraciones mantenidas por la comunidad en el [Directorio de Integraciones de Astro](https://astro.build/integrations/). Incluso puedes usar la [API de Integración de Astro (EN)](/es/reference/integrations-reference/) para construir tu propia integración personalizada para extender las características de tu proyecto.
Para convertir otros tipos de sitios, como un portafolio o un blog, consulta más plantillas oficiales de inicio en [astro.new](https://astro.new). Encontrarás un enlace al repositorio de GitHub de cada proyecto, así como enlaces de un solo clic para abrir un proyecto en funcionamiento en los entornos de desarrollo en línea StackBlitz y CodeSandbox.
## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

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