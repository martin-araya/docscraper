---
title: Despliega tu sitio Astro en Netlify | Docs
source_url: https://docs.astro.build/es/guides/deploy/netlify
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.063051Z'
content_hash: 69ef3d55d12d7a4948d4423bdf863c88b9e86357d102f210b2491bbc4d576f93
breadcrumbs: []
parent: null
order: 88
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.063051+00:00'
---

# Despliega tu sitio Astro en Netlify <a id="_top"></a>

[Netlify](https://netlify.com) ofrece alojamiento y servicios de backend serverless para aplicaciones web y sitios web estáticos. ¡Cualquier sitio Astro puede alojarse en Netlify!
Esta guía incluye instrucciones para desplegar en Netlify a través de la interfaz del sitio web o de la CLI de Netlify.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto Astro puede desplegarse en Netlify de tres maneras diferentes: como un sitio estático, como un sitio renderizado en el servidor o como un sitio renderizado en el edge.
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto Astro es un sitio estático por defecto. No necesitas ninguna configuración adicional para desplegar un sitio estático de Astro en Netlify.
### Adaptador para renderizado bajo demanda <a id="adaptador-para-renderizado-bajo-demanda"></a>
[Sección titulada «Adaptador para renderizado bajo demanda»](#adaptador-para-renderizado-bajo-demanda)

Añade [el adaptador de Netlify (EN)](/es/guides/integrations-guide/netlify/) para habilitar el renderizado bajo demanda en tu proyecto Astro y desplegarlo en Netlify con el siguiente comando `` astro add ``. Esto instalará el adaptador y realizará los cambios apropiados en tu archivo `astro.config.mjs` en un solo paso.
*Ventana de terminal*

```bash
npx astro add netlify
```
Consulta la [guía del adaptador de Netlify (EN)](/es/guides/integrations-guide/netlify/) para instalarlo manualmente en su lugar, o para ver más opciones de configuración, como desplegar el middleware de Astro de tu proyecto usando las Edge Functions de Netlify.

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar en Netlify a través de la interfaz del sitio web o usando la CLI (interfaz de línea de comandos) de Netlify. El proceso es el mismo para los sitios Astro estáticos y para los que usan renderizado bajo demanda.
### Despliegue desde la interfaz del sitio web <a id="despliegue-desde-la-interfaz-del-sitio-web"></a>
[Sección titulada «Despliegue desde la interfaz del sitio web»](#despliegue-desde-la-interfaz-del-sitio-web)

Si tu proyecto está almacenado en GitHub, GitLab, BitBucket o Azure DevOps, puedes usar la interfaz del sitio web de Netlify para desplegar tu sitio Astro.
1. Haz clic en `Add a new site` en tu [panel de Netlify](https://app.netlify.com/)
2. Elige `Import an existing project`
Cuando importes tu repositorio de Astro desde tu proveedor de Git, Netlify debería detectar y rellenar automáticamente los ajustes de configuración correctos por ti.
3. Asegúrate de que se hayan ingresado los siguientes ajustes y luego presiona el botón `Deploy`:

Después de desplegar, serás redirigido a la página de resumen del sitio. Allí puedes editar los detalles de tu sitio.

  - **Comando de compilación:** `` astro build `` o `` npm run build ``
  - **Directorio de publicación:** `dist`

Cualquier cambio futuro en tu repositorio de origen activará despliegues de vista previa y de producción según tu configuración de despliegue.
#### Archivo `netlify.toml` <a id="archivo-netlifytoml"></a>
[Sección titulada «Archivo netlify.toml»](#archivo-netlifytoml)

Opcionalmente, puedes crear un nuevo archivo `netlify.toml` en el nivel superior del repositorio de tu proyecto para configurar tu comando de compilación y tu directorio de publicación, así como otros ajustes del proyecto, incluyendo variables de entorno y redirecciones. Netlify leerá este archivo y configurará tu despliegue automáticamente.
Para configurar los ajustes por defecto, crea un archivo `netlify.toml` con el siguiente contenido:
```toml
[build]  command = "npm run build"  publish = "dist"
```
Más información en [“Desplegar un repositorio Git de Astro existente”](https://www.netlify.com/blog/how-to-deploy-astro/#deploy-an-existing-git-repository-to-netlify) en el blog de Netlify

### Despliegue con la CLI <a id="despliegue-con-la-cli"></a>
[Sección titulada «Despliegue con la CLI»](#despliegue-con-la-cli)

También puedes crear un nuevo sitio en Netlify y vincular tu repositorio Git instalando y usando la [CLI de Netlify](https://cli.netlify.com/).
1. Instala la CLI de Netlify de forma global

*Ventana de terminal*

```bash
npm install --global netlify-cli
```
2. Ejecuta `` netlify login `` y sigue las instrucciones para iniciar sesión y autorizar a Netlify
3. Ejecuta `` netlify init `` y sigue las instrucciones
4. Confirma tu comando de construcción (`` astro build ``)
La CLI detectará automáticamente los ajustes de construcción (`` astro build ``) y el directorio de despliegue (`dist`), y te ofrecerá generar automáticamente [un archivo `netlify.toml`](#archivo-netlifytoml) con esos ajustes.
5. Construye y despliega haciendo push a Git
La CLI añadirá una clave de despliegue (deploy key) al repositorio, lo que significa que tu sitio se reconstruirá automáticamente en Netlify cada vez que hagas `` git push ``.
Más detalles de Netlify sobre [cómo desplegar un sitio Astro usando la CLI de Netlify](https://www.netlify.com/blog/how-to-deploy-astro/#link-your-astro-project-and-deploy-using-the-netlify-cli)

### Establecer una versión de Node.js <a id="establecer-una-versión-de-nodejs"></a>
[Sección titulada «Establecer una versión de Node.js»](#establecer-una-versión-de-nodejs)

Si estás usando una [imagen de compilación](https://docs.netlify.com/configure-builds/get-started/#build-image-selection) heredada (Xenial) en Netlify, asegúrate de que tu versión de Node.js esté establecida. Astro requiere `v22.23.4` o superior.
Puedes [especificar tu versión de Node.js en Netlify](https://docs.netlify.com/configure-builds/manage-dependencies/#node-js-and-javascript) usando:
- un archivo [`.nvmrc`](https://github.com/nvm-sh/nvm#nvmrc) en tu directorio base.
- una variable de entorno `NODE_VERSION` en los ajustes de tu sitio usando el panel de proyecto de Netlify.

## Usar Netlify Functions <a id="usar-netlify-functions"></a>
[Sección titulada «Usar Netlify Functions»](#usar-netlify-functions)

No se requiere ninguna configuración especial para usar Netlify Functions con Astro. ¡Añade un directorio `netlify/functions` en la raíz de tu proyecto y sigue [la documentación de Netlify Functions](https://docs.netlify.com/functions/overview/) para comenzar!
## Ejemplos <a id="ejemplos"></a>
[Sección titulada «Ejemplos»](#ejemplos)

- [Desplegar un sitio de Astro con formularios, funciones sin servidor y redirecciones](https://www.netlify.com/blog/deploy-an-astro-site-with-forms-serverless-functions-and-redirects/) — Blog de Netlify
- [Vídeo del proceso de despliegue](https://youtu.be/GrSLYq6ZTes) — Canal de YouTube de Netlify

## Más guías de implementación

- 
- 
	
			![](/logos/aws.svg)

### [
				AWS
			](/es/guides/deploy/aws/)
- 
- 
		
	
			![](/logos/flightcontrol.svg)

### [
				AWS via Flightcontrol
			](/es/guides/deploy/aws-via-flightcontrol/)
- 
- 
		
	
			![](/logos/sst.svg)

### [
				AWS via SST
			](/es/guides/deploy/aws-via-sst/)
- 
- 
		
	
			![](/logos/azion.svg)

### [
				Azion
			](/es/guides/deploy/azion/)
- 
- 
		
	
			![](/logos/buddy.svg)

### [
				Buddy
			](/es/guides/deploy/buddy/)
- 
- 
		
	
			![](/logos/cleavr.svg)

### [
				Cleavr
			](/es/guides/deploy/cleavr/)
- 
- 
		
	
			![](/logos/clever-cloud.svg)

### [
				Clever Cloud
			](/es/guides/deploy/clever-cloud/)
- 
- 
		
	
			![](/logos/cloudflare-pages.svg)

### [
				Cloudflare
			](/es/guides/deploy/cloudflare/)
- 
- 
		
	
			![](/logos/cloudray.svg)

### [
				CloudRay
			](/es/guides/deploy/cloudray/)
- 
- 
		
	
			![](/logos/deno.svg)

### [
				Deno Deploy
			](/es/guides/deploy/deno/)
- 
- 
		
	
			![](/logos/deployhq.svg)

### [
				DeployHQ
			](/es/guides/deploy/deployhq/)
- 
- 
		
	
			![](/logos/edgeone-pages.svg)

### [
				EdgeOne Pages
			](/es/guides/deploy/edgeone-pages/)
- 
- 
		
	
			![](/logos/firebase.svg)

### [
				Firebase
			](/es/guides/deploy/firebase/)
- 
- 
		
	
			![](/logos/fleek.svg)

### [
				Fleek
			](/es/guides/deploy/fleek/)
- 
- 
		
	
			![](/logos/flyio.svg)

### [
				Fly.io
			](/es/guides/deploy/flyio/)
- 
- 
		
	
			![](/logos/github.svg)

### [
				GitHub Pages
			](/es/guides/deploy/github/)
- 
- 
		
	
			![](/logos/gitlab.svg)

### [
				GitLab Pages
			](/es/guides/deploy/gitlab/)
- 
- 
		
	
			![](/logos/google-cloud.svg)

### [
				Google Cloud
			](/es/guides/deploy/google-cloud/)
- 
- 
		
	
			![](/logos/heroku.svg)

### [
				Heroku
			](/es/guides/deploy/heroku/)
- 
- 
		
	
			![](/logos/hostinger.svg)

### [
				Hostinger
			](/es/guides/deploy/hostinger/)
- 
- 
		
	
			![](/logos/ishosting.svg)

### [
				is\*hosting
			](/es/guides/deploy/ishosting/)
- 
- 
		
	
			![](/logos/microsoft-azure.svg)

### [
				Microsoft Azure
			](/es/guides/deploy/microsoft-azure/)
- 
- 
		
	
			![](/logos/netlify.svg)

### [
				Netlify
			](/es/guides/deploy/netlify/)
- 
- 
		
	
			![](/logos/prisma.svg)

### [
				Prisma Compute
			](/es/guides/deploy/prisma-compute/)
- 
- 
		
	
			![](/logos/railway.svg)

### [
				Railway
			](/es/guides/deploy/railway/)
- 
- 
		
	
			![](/logos/render.svg)

### [
				Render
			](/es/guides/deploy/render/)
- 
- 
		
	
			![](/logos/seenode.svg)

### [
				Seenode
			](/es/guides/deploy/seenode/)
- 
- 
		
	
			![](/logos/sevalla.svg)

### [
				Sevalla
			](/es/guides/deploy/sevalla/)
- 
- 
		
	
			![](/logos/stormkit.svg)

### [
				Stormkit
			](/es/guides/deploy/stormkit/)
- 
- 
		
	
			![](/logos/surge.svg)

### [
				Surge
			](/es/guides/deploy/surge/)
- 
- 
		
	
			![](/logos/vercel.svg)

### [
				Vercel
			](/es/guides/deploy/vercel/)
- 
- 
		
	
			![](/logos/wix.svg)

### [
				Wix
			](/es/guides/deploy/wix/)
- 
- 
		
	
			![](/logos/zeabur.svg)

### [
				Zeabur
			](/es/guides/deploy/zeabur/)
- 
- 
		
	
			![](/logos/zephyr.svg)

### [
				Zephyr Cloud
			](/es/guides/deploy/zephyr/)
- 
- 
		
	
			![](/logos/zerops.svg)

### [
				Zerops
			](/es/guides/deploy/zerops/)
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