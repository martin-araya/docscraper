---
title: Despliega tu sitio de Astro en Firebase Hosting de Google | Docs
source_url: https://docs.astro.build/es/guides/deploy/firebase
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.690452Z'
content_hash: 1b2c96b388029eaccf2a58a8757864ed47e4832c8c2a56a34e633ba1f3fc216b
breadcrumbs: []
parent: null
order: 78
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.690452+00:00'
---

# Despliega tu sitio de Astro en Firebase Hosting de Google <a id="_top"></a>

[Firebase Hosting](https://firebase.google.com/products/hosting) es un servicio proporcionado por la plataforma de desarrollo de aplicaciones [Firebase](https://firebase.google.com/) de Google, que se puede utilizar para desplegar un sitio de Astro.
Consulta nuestra guía separada para [agregar servicios de backend de Firebase](/es/guides/backend/firebase/) como bases de datos, autenticación y almacenamiento.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto de Astro se puede desplegar en Firebase como un sitio estático o como un sitio renderizado del lado del servidor (SSR).
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto de Astro es un sitio estático de forma predeterminada. No necesitas ninguna configuración adicional para desplegar un sitio estático de Astro en Firebase.
### Adaptador para SSR <a id="adaptador-para-ssr"></a>
[Sección titulada «Adaptador para SSR»](#adaptador-para-ssr)

Para habilitar SSR en tu proyecto de Astro y desplegarlo en Firebase, agrega el adaptador de Node.js.
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

1. Instala la [Firebase CLI](https://github.com/firebase/firebase-tools). Esta es una herramienta de línea de comandos que te permite interactuar con Firebase desde la terminal.




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install firebase-tools ``
	

	
	
		Ventana de terminal`` pnpm add firebase-tools ``
	

	
	
		Ventana de terminal`` yarn add firebase-tools ``
2. Autentica la Firebase CLI con tu cuenta de Google. Esto abrirá una ventana del navegador donde podrás iniciar sesión en tu cuenta de Google.




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` npx firebase login ``
	

	
	
		Ventana de terminal`` pnpm exec firebase login ``
	

	
	
		Ventana de terminal`` yarn firebase login ``
3. Habilita el soporte experimental para frameworks web. Esta es una característica experimental que permite a la Firebase CLI detectar y configurar tus ajustes de despliegue para Astro.




	
				
					
							[
								
								npm
							](#tab-panel-2-0)
						
							[
								
								pnpm
							](#tab-panel-2-1)
						
							[
								
								Yarn
							](#tab-panel-2-2)
						
				
			
	
	
	
		Ventana de terminal`` npx firebase experiments:enable webframeworks ``
	

	
	
		Ventana de terminal`` pnpm exec firebase experiments:enable webframeworks ``
	

	
	
		Ventana de terminal`` yarn firebase experiments:enable webframeworks ``
4. Inicializa Firebase Hosting en tu proyecto. Esto creará los archivos `firebase.json` y `.firebaserc` en la raíz de tu proyecto.




	
				
					
							[
								
								npm
							](#tab-panel-3-0)
						
							[
								
								pnpm
							](#tab-panel-3-1)
						
							[
								
								Yarn
							](#tab-panel-3-2)
						
				
			
	
	
	
		Ventana de terminal`` npx firebase init hosting ``
	

	
	
		Ventana de terminal`` pnpm exec firebase init hosting ``
	

	
	
		Ventana de terminal`` yarn firebase init hosting ``
5. Despliega tu sitio en Firebase Hosting. Esto construirá tu sitio de Astro y lo desplegará en Firebase.




	
				
					
							[
								
								npm
							](#tab-panel-4-0)
						
							[
								
								pnpm
							](#tab-panel-4-1)
						
							[
								
								Yarn
							](#tab-panel-4-2)
						
				
			
	
	
	
		Ventana de terminal`` npx firebase deploy --only hosting ``
	

	
	
		Ventana de terminal`` pnpm exec firebase deploy --only hosting ``
	

	
	
		Ventana de terminal`` yarn firebase deploy --only hosting ``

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