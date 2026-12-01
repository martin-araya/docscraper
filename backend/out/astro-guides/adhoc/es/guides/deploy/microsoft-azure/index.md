---
title: Despliega tu sitio de Astro en Microsoft Azure | Docs
source_url: https://docs.astro.build/es/guides/deploy/microsoft-azure
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.541902Z'
content_hash: ed5e2d723a9b20f51e41e6b066bb4d2564776445ecad485226e06a111d13cf5e
breadcrumbs: []
parent: null
order: 87
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.541902+00:00'
---

# Despliega tu sitio de Astro en Microsoft Azure <a id="_top"></a>

[Azure](https://azure.microsoft.com/) es una plataforma en la nube de Microsoft. Puedes desplegar tu sitio de Astro con el servicio [Static Web Apps](https://aka.ms/staticwebapps) de Microsoft Azure.
Esta guía te explica cómo desplegar tu sitio de Astro alojado en GitHub utilizando Visual Studio Code. Por favor, consulta las guías de Microsoft para utilizar una [tarea de Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/azure-static-web-app-v0?view=azure-pipelines) para otras configuraciones.
## Requisitos previos <a id="requisitos-previos"></a>
[Sección titulada «Requisitos previos»](#requisitos-previos)

Para seguir esta guía, necesitarás:
- Una cuenta de Azure y una clave de suscripción. Puedes crear una [cuenta gratuita de Azure aquí](https://azure.microsoft.com/free).
- El código de tu aplicación subido a [GitHub](https://github.com/).
- La [extensión de SWA](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azurestaticwebapps) en [Visual Studio Code](https://code.visualstudio.com/).

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

1. Abre tu proyecto en VS Code.
2. Abre la extensión Static Web Apps, inicia sesión en Azure y haz clic en el botón **+** para crear una nueva Static Web App. Se te pedirá que indiques qué clave de suscripción deseas usar.
3. Sigue el asistente iniciado por la extensión para asignarle un nombre a tu aplicación, elegir un ajuste preestablecido de framework y especificar la raíz de la aplicación (generalmente `/`) y la ubicación de los archivos compilados (usa `/dist`). Astro no aparece en las plantillas predefinidas de Azure, por lo que tendrás que seleccionar `custom`. El asistente se ejecutará y creará una [GitHub Action](https://github.com/features/actions) en la carpeta `.github` de tu repo. (Esta carpeta se creará automáticamente si aún no existe.)

La GitHub Action desplegará tu aplicación (puedes ver su progreso en la pestaña Actions de tu repositorio en GitHub). Cuando finalice con éxito, podrás ver tu aplicación en la dirección que se muestra en la ventana de progreso de la extensión de SWA haciendo clic en el botón **Browse Website** (este aparecerá después de que la GitHub Action se haya ejecutado).
## Problemas conocidos <a id="problemas-conocidos"></a>
[Sección titulada «Problemas conocidos»](#problemas-conocidos)

El archivo YAML de la GitHub Action que se genera automáticamente asume el uso de Node 14. Esto provoca que la compilación de Astro falle. Para resolverlo, actualiza el archivo package.json de tu proyecto con este fragmento.
```plaintext
  "engines": {    "node": ">=22.23.4"  },
```

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Documentación de Microsoft Azure Static Web Apps](https://learn.microsoft.com/en-us/azure/static-web-apps/)

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Despliegue de un sitio web Astro en Azure Static Web Apps](https://www.blueboxes.co.uk/deploying-an-astro-website-to-azure-static-web-apps)
- [Despliegue de un sitio estático Astro en Azure Static Web Apps usando GitHub Actions](https://agramont.net/blog/create-static-site-astro-azure-ssg/#automate-deployment-with-github-actions)
- [Despliegue de un sitio Astro en Azure Static Web Apps con la CLI desde GitHub Actions](https://www.eliostruyf.com/deploy-astro-azure-static-web-apps-github-cli/)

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