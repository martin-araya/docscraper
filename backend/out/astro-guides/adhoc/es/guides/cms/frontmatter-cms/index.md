---
title: Front Matter CMS y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/frontmatter-cms
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.658017Z'
content_hash: bab5adc4d9c2f8f8fbc2b3f70afd3419477837d1bbda46da2de66438c77736df
breadcrumbs: []
parent: null
order: 33
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.658017+00:00'
---

# Front Matter CMS y Astro <a id="_top"></a>

[Front Matter CMS](https://frontmatter.codes/) lleva el CMS a tu editor, permitiéndote crear y previsualizar contenido en tiempo real dentro de Visual Studio Code.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

En esta sección, veremos cómo agregar Front Matter CMS a tu proyecto de Astro.
### Requisitos previos <a id="requisitos-previos"></a>
[Sección titulada «Requisitos previos»](#requisitos-previos)

- Visual Studio Code
- Usa la [plantilla de blog de Astro](https://github.com/withastro/astro/tree/main/examples/blog) para proporcionar la configuración base y el contenido de ejemplo para comenzar con Front Matter CMS.

### Instalar la extensión Front Matter CMS <a id="instalar-la-extensión-front-matter-cms"></a>
[Sección titulada «Instalar la extensión Front Matter CMS»](#instalar-la-extensión-front-matter-cms)

Puedes obtener la extensión desde el [Visual Studio Code Marketplace - Front Matter](https://marketplace.visualstudio.com/items?itemName=eliostruyf.vscode-front-matter) o haciendo clic en el siguiente enlace: [abrir la extensión Front Matter CMS en VS Code](vscode:extension/eliostruyf.vscode-front-matter)
### Inicialización del proyecto <a id="inicialización-del-proyecto"></a>
[Sección titulada «Inicialización del proyecto»](#inicialización-del-proyecto)

Una vez que Front Matter CMS esté instalado, obtendrás un nuevo ícono en la barra de actividad. Se abrirá el panel **Front Matter CMS** en la barra lateral principal cuando hagas clic en él. Sigue los siguientes pasos para inicializar tu proyecto:
- Haz clic en el botón **Initialize project** en el panel de Front Matter
- Se abrirá la pantalla de bienvenida y podrás comenzar a inicializar el proyecto
- Haz clic en el primer paso para **Initialize project**
- Como Astro es uno de los frameworks soportados, puedes seleccionarlo de la lista
- Registra tus carpetas de contenido, en este caso, la carpeta `src/content/blog`.
- Se te pedirá que ingreses el nombre de la carpeta. Por defecto, toma el nombre de la carpeta.
- Haz clic en **Show the dashboard** para abrir el panel de control de contenido

### Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Una vez que el proyecto esté inicializado, obtendrás un archivo de configuración `frontmatter.json` y una carpeta `.frontmatter` en la raíz de tu proyecto.
- 

> **Directorio.frontmatter/**

  - 

> **Directoriodatabase/**

    - mediaDb.json
- 

> **Directoriosrc/**

  - …
- astro.config.mjs
- **frontmatter.json**
- package.json

#### Configuración del tipo de contenido <a id="configuración-del-tipo-de-contenido"></a>
[Sección titulada «Configuración del tipo de contenido»](#configuración-del-tipo-de-contenido)

Los tipos de contenido son la forma en que Front Matter CMS gestiona tu contenido. Cada tipo de contenido contiene un conjunto de campos, que se pueden definir por tipo de contenido que desees usar en tu sitio web.
Los campos corresponden al front matter del contenido de tu página.
Puedes configurar los tipos de contenido en el archivo `frontmatter.json`.
- Abre el archivo `frontmatter.json`
- Reemplaza el array `frontMatter.taxonomy.contentTypes` con la siguiente configuración de tipos de contenido:

*frontmatter.json*

```json
"frontMatter.taxonomy.contentTypes": [  {    "name": "default",    "pageBundle": false,    "previewPath": "'blog'",    "filePrefix": null,    "fields": [      {        "title": "Title",        "name": "title",        "type": "string",        "single": true      },      {        "title": "Description",        "name": "description",        "type": "string"      },      {        "title": "Publishing date",        "name": "pubDate",        "type": "datetime",        "default": "{{now}}",        "isPublishDate": true      },      {        "title": "Content preview",        "name": "heroImage",        "type": "image",        "isPreviewImage": true      }    ]  }]
```

### Previsualiza tus artículos en el editor <a id="previsualiza-tus-artículos-en-el-editor"></a>

Desde el panel **Front Matter CMS**, haz clic en el botón **Start server**. Esta acción inicia el servidor de desarrollo local de Astro. Una vez en funcionamiento, puedes abrir el panel de control de contenido, seleccionar uno de los artículos y hacer clic en el botón **Open preview** para abrir el artículo en el editor.
### Crear nuevos artículos <a id="crear-nuevos-artículos"></a>
[Sección titulada «Crear nuevos artículos»](#crear-nuevos-artículos)

Abre el **Panel de control de Front Matter CMS**; puedes hacerlo de la siguiente manera:
- Abre el panel de control de contenido de Front Matter CMS
- Haz clic en el botón **Create content**
- Front Matter te pedirá el título del artículo. Rellénalo y presiona enter
- Tu nuevo artículo se creará y se abrirá en el editor. Puedes comenzar a escribir tu artículo.

### Usando Markdoc con Front Matter CMS <a id="usando-markdoc-con-front-matter-cms"></a>
[Sección titulada «Usando Markdoc con Front Matter CMS»](#usando-markdoc-con-front-matter-cms)

Para usar Markdoc con Front Matter CMS, debes configurar esto en `frontMatter.content.supportedFileTypes`. Esta configuración permite que el CMS sepa qué tipos de archivos puede procesar.
Puedes configurar la opción de la siguiente manera:
*frontmatter.json*

```json
"frontMatter.content.supportedFileTypes": [ "md", "markdown", "mdx", "mdoc" ]
```

Para permitir que tu contenido se cree como Markdoc, especifica la propiedad `fileType` en el tipo de contenido.
*frontmatter.json*

```json
"frontMatter.taxonomy.contentTypes": [  {    "name": "default",    "pageBundle": false,    "previewPath": "'blog'",    "filePrefix": null,    "fileType": "mdoc",    "fields": [      {        "title": "Title",        "name": "title",        "type": "string",        "single": true      },      {        "title": "Description",        "name": "description",        "type": "string"      },      {        "title": "Publishing date",        "name": "pubDate",        "type": "datetime",        "default": "{{now}}",        "isPublishDate": true      },      {        "title": "Content preview",        "name": "heroImage",        "type": "image",        "isPreviewImage": true      }    ]  }]
```

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Front Matter CMS](https://frontmatter.codes/)
- [Documentación de Front Matter CMS](https://frontmatter.codes/docs/)
- [Primeros pasos con Astro y Front Matter CMS](https://youtu.be/xb6pZiier_E)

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