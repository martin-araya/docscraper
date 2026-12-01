---
title: Decap CMS y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/decap-cms
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.092253Z'
content_hash: 31a0de8c268ada37b5c3646c1ef9d4d075cf123ec2b65548d8498e8955dfd78d
breadcrumbs: []
parent: null
order: 28
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.092253+00:00'
---

# Decap CMS y Astro <a id="_top"></a>

[Decap CMS](https://www.decapcms.org/) (anteriormente Netlify CMS) es un sistema de gestión de contenidos de código abierto basado en Git.
Decap te permite aprovechar al máximo todas las funciones de Astro, incluyendo la optimización de imágenes y las colecciones de contenido.
Decap añade una ruta (normalmente `/admin`) a tu proyecto que cargará una aplicación de React para permitir a los usuarios autorizados gestionar contenido directamente desde el sitio web desplegado. Decap hará commit de los cambios directamente en el repositorio de origen de tu proyecto de Astro.
## Instalando DecapCMS <a id="instalando-decapcms"></a>
[Sección titulada «Instalando DecapCMS»](#instalando-decapcms)

Hay dos opciones para añadir Decap a Astro:
1. [Instala Decap mediante un gestor de paquetes](https://decapcms.org/docs/install-decap-cms/#installing-with-npm) con el siguiente comando:




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install decap-cms-app ``
	

	
	
		Ventana de terminal`` pnpm add decap-cms-app ``
	

	
	
		Ventana de terminal`` yarn add decap-cms-app ``
2. Importa el paquete en una etiqueta `<script>` en el `<body>` de tu página

*/admin*

```html
<body>  <!-- Incluye el script que compila la página y hace funcionar Decap CMS -->  <script src="https://unpkg.com/decap-cms@^3.1.2/dist/decap-cms.js"></script></body>
```

## Configuración <a id="configuración"></a>
[Sección titulada «Configuración»](#configuración)

1. Crea una carpeta estática de administración en `public/admin/`
2. Añade `config.yml` a `public/admin/`:
Directoriopublic
Directorioadmin
config.yml
3. Para añadir soporte para colecciones de contenido, configura cada esquema en `config.yml`. El siguiente ejemplo configura una colección `blog`, definiendo un `label` para la propiedad del frontmatter de cada entrada:

*/public/admin/config.yml*

```yml
collections:  - name: "blog" # Usado en rutas, p. ej., /admin/collections/blog    label: "Blog" # Usado en la interfaz de usuario    folder: "src/content/blog" # La ruta a la carpeta donde se almacenan los documentos    create: true # Permite a los usuarios crear nuevos documentos en esta colección    fields: # Los campos para cada documento, generalmente en el frontmatter      - { label: "Diseño", name: "layout", widget: "hidden", default: "blog" }      - { label: "Título", name: "title", widget: "string" }      - { label: "Fecha de publicación", name: "date", widget: "datetime" }      - { label: "Imagen destacada", name: "thumbnail", widget: "image" }      - { label: "Calificación (escala del 1 al 5)", name: "rating", widget: "number" }      - { label: "Cuerpo", name: "body", widget: "markdown" }
```
4. Añade la ruta `admin` para tu aplicación de React en `src/pages/admin.html`.
Directoriopublic
Directorioadmin
config.ymlDirectoriosrc
Directoriopages
admin.html

*/src/pages/admin.html*

```html
<!doctype html><html lang="es">  <head>    <meta charset="utf-8" />    <meta name="viewport" content="width=device-width, initial-scale=1.0" />    <meta name="robots" content="noindex" />    <link href="config.yml" type="text/yaml" rel="cms-config-url" />    <title>Gestor de contenido</title>  </head>  <body>    <script src="https://unpkg.com/decap-cms@^3.1.2/dist/decap-cms.js"></script>  </body></html>
```
5. Para habilitar la subida de archivos multimedia a una carpeta específica a través del editor de Decap, añade las rutas adecuadas:

*/public/admin/config.yml*

```yml
media_folder: "src/assets/images" # Ubicación donde se almacenarán los archivos en el repositoriopublic_folder: "src/assets/images" # El atributo src para los archivos multimedia subidos
```

Consulta [la documentación de configuración de Decap CMS](https://decapcms.org/docs/configure-decap-cms/) para obtener instrucciones completas y opciones.
## Uso <a id="uso"></a>
[Sección titulada «Uso»](#uso)

Navega a `tusitio.com/admin/` para usar el editor de Decap CMS.
## Autenticación <a id="autenticación"></a>
[Sección titulada «Autenticación»](#autenticación)

### Decap CMS con Netlify Identity <a id="decap-cms-con-netlify-identity"></a>
[Sección titulada «Decap CMS con Netlify Identity»](#decap-cms-con-netlify-identity)

Decap CMS fue desarrollado originalmente por Netlify y cuenta con soporte de primer nivel para [Netlify Identity](https://docs.netlify.com/security/secure-access-to-sites/identity/).
Al desplegar en Netlify, configura Identity para tu proyecto a través del panel de control de Netlify e incluye el [Netlify Identity Widget](https://github.com/netlify/netlify-identity-widget) en la ruta `admin` de tu proyecto. Opcionalmente, incluye el Identity Widget en la página de inicio de tu sitio si planeas invitar a nuevos usuarios por correo electrónico.
### Decap CMS con clientes OAuth externos <a id="decap-cms-con-clientes-oauth-externos"></a>
[Sección titulada «Decap CMS con clientes OAuth externos»](#decap-cms-con-clientes-oauth-externos)

Al desplegar en proveedores de alojamiento distintos de Netlify, debes crear tus propias rutas OAuth.
En Astro, esto se puede hacer con rutas renderizadas bajo demanda en tu proyecto configuradas con [un adaptador](/es/guides/on-demand-rendering/) habilitado.
Consulta la [documentación de OAuth de Decap](https://decapcms.org/docs/external-oauth-clients/) para ver una lista de clientes OAuth compatibles y mantenidos por la comunidad.
## Recursos de la Comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la Comunidad»](#recursos-de-la-comunidad)

- Plantilla de Netlify Identity: [astro-decap-ssg-netlify](https://github.com/OliverSpeir/astro-decap-ssg-netlify-identity)
- Plantilla de Astro con rutas OAuth renderizadas bajo demanda: [astro-decap-starter-ssr](https://github.com/OliverSpeir/astro-decap-starter-ssr)
- Artículo de blog: [Crea el contenido de tu sitio de Astro con CMS basados en Git](https://aalam.vercel.app/blog/astro-and-git-cms-netlify) por Aftab Alam
- Tutorial de YouTube: [¡Crea un blog personalizado con Astro y NetlifyCMS en MINUTOS!](https://www.youtube.com/watch?v=3yip2wSRX_4) por Kumail Pirzada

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