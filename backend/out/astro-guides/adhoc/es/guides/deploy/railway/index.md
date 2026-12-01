---
title: Despliega tu sitio de Astro con Railway | Docs
source_url: https://docs.astro.build/es/guides/deploy/railway
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.562278Z'
content_hash: e25b0a12ebf562d8dfa5c2b80312bed5a50832397e92479004916cb726a6151b
breadcrumbs: []
parent: null
order: 90
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.562278+00:00'
---

# Despliega tu sitio de Astro con Railway <a id="_top"></a>

[Railway](https://railway.com?utm_medium=integration&utm_source=button&utm_campaign=astro) es una plataforma de despliegue creada para simplificar tu infraestructura, desde los servidores hasta la observabilidad, con una experienca de desarrollo unificada.
Esta guía sirve para desplegar un sitio estático de Astro en Railway utilizando la interfaz web o la herramienta CLI de Railway.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

El sistema de compilación predeterminado de Railway, [Railpack](https://docs.railway.com/reference/railpack), compila automáticamente tu proyecto de Astro como un sitio estático.
## Despliegue a través de la plantilla de Railway <a id="despliegue-a-través-de-la-plantilla-de-railway"></a>
[Sección titulada «Despliegue a través de la plantilla de Railway»](#despliegue-a-través-de-la-plantilla-de-railway)

Si no tienes todavía un proyecto de Astro, y estás empezando desde cero:
1. Dirígete a la plantilla de Astro en Railway: [railway.com/deploy/astro-starter](https://railway.com/deploy/astro-starter?utm_medium=integration&utm_source=docs&utm_campaign=astro).
2. Da clic en “Deploy Now” e inicia sesión con tu cuenta de GitHub para dar permisos a Railway. Esto desplegará una plantilla de Astro en tu nueva cuenta de Railway.
3. Exporta el código del servicio a tu propio repositorio de GitHub siguiendo [esta guía](https://docs.railway.com/guides/deploy#eject-from-template-repository?utm_medium=integration&utm_source=docs&utm_campaign=astro). Esto te permitirá mantener el repositorio desplegado, a la vez que lo personalizas con tu propio código.

## Despliegue a través de la interfaz web <a id="despliegue-a-través-de-la-interfaz-web"></a>
[Sección titulada «Despliegue a través de la interfaz web»](#despliegue-a-través-de-la-interfaz-web)

Si ya tienes un proyecto de Astro y lo quieres desplegar pero no tienes una cuenta de Railway:
1. Crea una [cuenta de Railway](https://railway.com/dashboard) e inicia sesión.
2. Desde el panel de control de Railway, crea un nuevo [proyecto](https://docs.railway.com/guides/projects).
3. Selecciona la opción para desplegar desde un repositorio de GitHub y selecciona tu proyecto de Astro.
4. Genera o añade un dominio personalizado desde la [configuración de red de tu proyecto](https://docs.railway.com/guides/public-networking#railway-provided-domain).

## Despliegue mediante la CLI de Railway <a id="despliegue-mediante-la-cli-de-railway"></a>
[Sección titulada «Despliegue mediante la CLI de Railway»](#despliegue-mediante-la-cli-de-railway)

Si ya tienes un proyecto de Astro y te gustaría desplegar con una cuenta ya existente de Railway:
1. [Instala](https://docs.railway.com/guides/cli#installing-the-cli) la herramienta CLI de Railway.
2. Inicia sesión con el comando `` railway login ``.
3. Desde tu proyecto de Astro, ejecuta `` railway init `` y elige un espacio de trabajo y un nombre para el proyecto.
4. Ejecuta `` railway up `` para desplegar tu proyecto en Railway.
5. Ejecuta `` railway domain `` para generar un dominio de servicio proporcionado por Railway.

## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Guía de Railway para desplegar una aplicación de Astro](https://docs.railway.com/guides/astro?utm_medium=integration&utm_source=docs&utm_campaign=astro)
- [Plantilla de inicio de Astro en Railway](https://railway.com/deploy/astro-starter?utm_medium=integration&utm_source=docs&utm_campaign=astro)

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