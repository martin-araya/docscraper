---
title: Migra un proyecto existente a Astro | Docs
source_url: https://docs.astro.build/es/guides/migrate-to-astro
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.892730Z'
content_hash: e9af812572b00de77ae35ff91a4c84ee205cb95262d8e8c22bc3a51621c4a888
breadcrumbs: []
parent: null
order: 136
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.892730+00:00'
---

# Migra un proyecto existente a Astro <a id="_top"></a>

**¿Listo para convertir tu sitio a Astro?** Consulta una de nuestras guías con consejos de migración.
## Guías de migración <a id="guías-de-migración"></a>
[Sección titulada «Guías de migración»](#guías-de-migración)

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

Ten en cuenta que muchas de estas páginas son **esbozos**: son colecciones de recursos esperando tu contribución.
## ¿Por qué migrar tu sitio a Astro? <a id="por-qué-migrar-tu-sitio-a-astro"></a>
[Sección titulada «¿Por qué migrar tu sitio a Astro?»](#por-qué-migrar-tu-sitio-a-astro)

Astro ofrece muchas ventajas: rendimiento, simplicidad y muchas de las funciones que quieres ya integradas en el framework. Cuando necesitas ampliar tu sitio, Astro ofrece varias [integraciones oficiales y de la comunidad](https://astro.build/integrations).
Migrar puede requerir menos trabajo del que crees.
Dependiendo de tu proyecto existente, puede que puedas usar:
- [Componentes de frameworks UI](/es/guides/framework-components/) directamente en Astro.
- [Hojas de estilo o librerías CSS](/es/guides/styling/), incluido Tailwind.
- [Archivos Markdown/MDX (EN)](/es/guides/markdown-content/), configurados con tus [plugins de remark y rehype (EN)](/es/guides/markdown-content/#markdown-processors) existentes.
- [Contenido desde un CMS](/es/guides/cms/) mediante una integración o API.

## ¿Qué proyectos puedo convertir a Astro? <a id="qué-proyectos-puedo-convertir-a-astro"></a>
[Sección titulada «¿Qué proyectos puedo convertir a Astro?»](#qué-proyectos-puedo-convertir-a-astro)

[Muchos sitios existentes pueden construirse con Astro](/es/concepts/why-astro/). Astro es ideal para sitios basados en contenido como blogs, landing pages, sitios de marketing y porfolios. Astro se integra con varios CMS headless populares, y te permite conectar carritos de eCommerce.
Astro te permite tener un sitio completamente estático, una app dinámica con rutas renderizadas bajo demanda, o una combinación de ambos con [control total sobre el renderizado del proyecto](/es/guides/on-demand-rendering/), lo que lo convierte en una gran alternativa a otros SSG o a sitios que necesitan obtener datos en tiempo real para ciertas páginas.
## ¿Cómo cambiará el diseño de mi proyecto? <a id="cómo-cambiará-el-diseño-de-mi-proyecto"></a>
[Sección titulada «¿Cómo cambiará el diseño de mi proyecto?»](#cómo-cambiará-el-diseño-de-mi-proyecto)

Dependiendo de tu proyecto existente, puede que necesites pensar de forma diferente sobre:
- Diseñar con [Astro Islands](/es/concepts/islands/#qu%C3%A9-es-una-isla) para evitar enviar JavaScript innecesario al navegador.
- Proporcionar interactividad del lado cliente con [etiquetas `<script>` del lado cliente](/es/guides/client-side-scripts/) o [componentes de frameworks UI](/es/guides/framework-components/).
- Gestionar [estado compartido](/es/recipes/sharing-state-islands/) con Nano Stores o local storage en lugar de hooks o wrappers globales de aplicación.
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