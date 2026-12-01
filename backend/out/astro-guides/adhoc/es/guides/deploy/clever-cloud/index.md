---
title: Despliega tu sitio Astro en Clever Cloud | Docs
source_url: https://docs.astro.build/es/guides/deploy/clever-cloud
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.404298Z'
content_hash: 950506faf55d402122f2bbc50fa15f9639f1db050f3bc501132c878b42e0a674
breadcrumbs: []
parent: null
order: 72
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.404298+00:00'
---

# Despliega tu sitio Astro en Clever Cloud <a id="_top"></a>

[Clever Cloud](https://www.clever.cloud) es una plataforma de nube europea que proporciona servicios automatizados y escalables.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Puedes desplegar proyectos Astro completamente estáticos y renderizados bajo demanda en Clever Cloud. Independientemente de tu modo `output` (pre-renderizado o [bajo demanda](/es/guides/on-demand-rendering/)), puedes elegir desplegar como una **aplicación estática** que se ejecuta utilizando un hook posterior a la construcción, o como una aplicación **Node.js**, que requiere alguna configuración manual en tu `package.json`.
### Scripts <a id="scripts"></a>
[Sección titulada «Scripts»](#scripts)

Si estás ejecutando una aplicación Node.js bajo demanda, actualiza tu script `start` para ejecutar el servidor Node. Las aplicaciones en Clever Cloud escuchan en el puerto **8080**.
*package.json*

```json
"scripts": {  "start": "node ./dist/server/entry.mjs --host 0.0.0.0 --port 8080",}
```

## Desplegar Astro desde la consola <a id="desplegar-astro-desde-la-consola"></a>
[Sección titulada «Desplegar Astro desde la consola»](#desplegar-astro-desde-la-consola)

Para desplegar tu proyecto Astro en Clever Cloud, necesitarás **crear una nueva aplicación**. El asistente de la aplicación te guiará a través de los pasos de configuración necesarios.
1. Desde la barra de menú lateral, haz clic en **Crear** \> **Una aplicación**
2. Elige cómo desplegar:

  - **Crear una aplicación completamente nueva**: para desplegar desde un repositorio local con Git
o
  - **Seleccionar un repositorio de GitHub**: para desplegar desde GitHub
3. Selecciona una aplicación **Node.js** o una **estática**.
4. Configura el tamaño mínimo para tu instancia y las opciones de escalabilidad. Los sitios Astro generalmente se pueden desplegar usando la instancia **Nano**. Dependiendo de las especificaciones y dependencias de tu proyecto, es posible que necesites ajustarlo mientras observas las métricas desde la página **Vista general**.
5. Selecciona una **región** para desplegar tu instancia.
6. Omite [conectar **Add-ons** a tu aplicación de Clever](https://www.clever.cloud/developers/doc/addons/) salvo que uses una base de datos o Keycloak.
7. Inyecta **variables de entorno**:

  - Para **Node.js**, configura las siguientes variables de entorno según tu gestor de paquetes:




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` CC_NODE_BUILD_TOOL="npm"CC_PRE_BUILD_HOOK="npm install && npm run astro telemetry disable && npm run build" ``
	

	
	
		Ventana de terminal`` CC_NODE_BUILD_TOOL="custom"CC_PRE_BUILD_HOOK="npm install -g pnpm && pnpm install"CC_CUSTOM_BUILD_TOOL="pnpm run astro telemetry disable && pnpm build" ``
	

	
	
		Ventana de terminal`` CC_NODE_BUILD_TOOL="yarn"CC_PRE_BUILD_HOOK="yarn && yarn run astro telemetry disable && yarn build" ``
  - Para una aplicación **estática**, agrega estas variables:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` CC_POST_BUILD_HOOK="npm run build"CC_PRE_BUILD_HOOK="npm install && npm run astro telemetry disable"CC_WEBROOT="/dist" ``
	

	
	
		Ventana de terminal`` CC_POST_BUILD_HOOK="pnpm build"CC_PRE_BUILD_HOOK="npm install -g pnpm && pnpm install && pnpm run astro telemetry disable"CC_WEBROOT="/dist" ``
	

	
	
		Ventana de terminal`` CC_POST_BUILD_HOOK="yarn build"CC_PRE_BUILD_HOOK="yarn && yarn run astro telemetry disable"CC_WEBROOT="/dist" ``
8. **¡Despliega!** Si estás desplegando desde **GitHub**, tu despliegue debería comenzar automáticamente. Si estás usando **Git**, copia el remoto y sube a la rama **master**.

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Documentación de Clever Cloud para desplegar una aplicación Node.js](https://www.clever.cloud/developers/doc/applications/nodejs/)
- [Documentación de Clever Cloud para desplegar Astro como una aplicación estática](https://www.clever.cloud/developers/guides/astro/)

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