---
title: Despliega tu sitio de Astro en Fleek | Docs
source_url: https://docs.astro.build/es/guides/deploy/fleek
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:39.577257Z'
content_hash: d1fd234d6858e01e9abcec0c04ce5fe2a7128c232771c70a6effac0c8ef939df
breadcrumbs: []
parent: null
order: 79
license: null
source_type: file
extracted_at: '2026-11-30T21:39:39.577257+00:00'
---

# Despliega tu sitio de Astro en Fleek <a id="_top"></a>

Puedes usar [Fleek](http://fleek.xyz/) para desplegar un sitio Astro estático en su red descentralizada optimizada para el borde.
Esta guía proporciona un recorrido completo para desplegar tu sitio Astro en Fleek utilizando la interfaz de usuario y la CLI de Fleek.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto Astro se puede desplegar en Fleek como un sitio estático.
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar en Fleek a través de la interfaz de usuario del sitio web o utilizando la CLI (interfaz de línea de comandos) de Fleek.
### Despliegue a través de la interfaz de la plataforma <a id="despliegue-a-través-de-la-interfaz-de-la-plataforma"></a>
[Sección titulada «Despliegue a través de la interfaz de la plataforma»](#despliegue-a-través-de-la-interfaz-de-la-plataforma)

1. Crea una cuenta en [Fleek](https://app.fleek.xyz).
2. Sube tu código a tu repositorio Git en línea (GitHub).
3. Importa tu proyecto a Fleek.
4. Fleek detectará automáticamente Astro y luego podrás configurar los ajustes correctos.
5. ¡Tu aplicación está desplegada!

### CLI de Fleek <a id="cli-de-fleek"></a>
[Sección titulada «CLI de Fleek»](#cli-de-fleek)

1. Instala la CLI de Fleek.

*Ventana de terminal*

```bash
# Necesitas tener Nodejs >= 18.18.2npm install -g @fleek-platform/cli
```
2. Inicia sesión en tu cuenta de Fleek desde tu terminal.

*Ventana de terminal*

```bash
fleek login
```
3. Ejecuta el comando de construcción para generar los archivos estáticos. Por defecto, estos se ubicarán en el directorio `dist/`.

*Ventana de terminal*

```bash
npm run build
```
4. Inicializa tu proyecto. Esto generará un archivo de configuración.

*Ventana de terminal*

```bash
fleek sites init
```
5. Se te pedirá que crees un nuevo sitio Fleek o que uses uno existente. Dale un nombre al sitio y selecciona el directorio donde se encuentra tu proyecto.
6. Despliega tu sitio.

*Ventana de terminal*

```bash
fleek sites deploy
```

## Aprende más <a id="aprende-más"></a>
[Sección titulada «Aprende más»](#aprende-más)
[Desplegar sitio desde la interfaz de usuario de Fleek](https://fleek.xyz/docs/platform/deployments/)
[Desplegar sitio desde la CLI de Fleek](https://fleek.xyz/docs/cli/hosting/)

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