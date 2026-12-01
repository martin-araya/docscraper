---
title: Despliega tu sitio de Astro con Seenode | Docs
source_url: https://docs.astro.build/es/guides/deploy/seenode
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.244031Z'
content_hash: aff717a87fa3665821d0dcf2a13df11ef349c00b9feb14f31d7bffc731e1c5ec
breadcrumbs: []
parent: null
order: 92
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.244031+00:00'
---

# Despliega tu sitio de Astro con Seenode <a id="_top"></a>

[Seenode](https://seenode.com) es una plataforma de despliegue para construir y desplegar aplicaciones web con bases de datos, con observabilidad incorporada y escalado automático. Los sitios de Astro pueden ser desplegados en Seenode usando renderizado del lado del servidor (SSR).
Esta guía incluye instrucciones para el despliegue en Seenode a través de su interfaz web.
## Configuración del Proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del Proyecto»](#configuración-del-proyecto)

### Adaptador para SSR <a id="adaptador-para-ssr"></a>
[Sección titulada «Adaptador para SSR»](#adaptador-para-ssr)

Para habilitar el renderizado bajo demanda de tu proyecto de Astro y desplegarlo en Seenode, agrega [el adaptador de Node.js (EN)](/es/guides/integrations-guide/node/) con el siguiente comando `` astro add ``. Esto instalará el adaptador y realizará los cambios apropiados en tu archivo `astro.config.mjs` en un solo paso.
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
npx astro add node
```

*Ventana de terminal*

```shell
pnpm astro add node
```

*Ventana de terminal*

```shell
yarn astro add node
```

Después de instalar el adaptador, actualiza tu archivo `astro.config.mjs` para configurar el servidor con los requerimientos de Seenode:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  output: 'server',  adapter: node({    mode: 'standalone'  }),  server: {    port: process.env.NODE_ENV === 'production' ? (Number(process.env.PORT) || 80) : 4321,    host: true  }});
```

Actualiza tu `package.json` para agregar un script de inicio que ejecute el servidor compilado:
*package.json*

```json
{  "scripts": {    "dev": "astro dev",    "build": "astro build",    "preview": "astro preview",    "start": "NODE_ENV=production node ./dist/server/entry.mjs"  }}
```
Revisa [la guia de despliegue de Astro de Seenode](https://seenode.com/docs/frameworks/javascript/astro/) para más opciones de configuración y resolución de problemas.

## Cómo Desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo Desplegar»](#cómo-desplegar)

Puedes desplegar en Seenode usando la interfaz web conectando tu repositorio de Git.
### Despliegue en su Interfaz Web <a id="despliegue-en-su-interfaz-web"></a>
[Sección titulada «Despliegue en su Interfaz Web»](#despliegue-en-su-interfaz-web)

1. Crea una [cuenta de Seenode](https://cloud.seenode.com) e inicia sesión.
2. Sube tu código a tu repositorio de Git (GitHub o GitLab).
3. Desde el [Panel de Seenode](https://cloud.seenode.com/dashboard/applications/web/create), crea un nuevo **Web Service** y conéctalo con tu repositorio.
4. Seenode detectará automáticamente tu proyecto de Astro. Configura las opciones de despliegue:

  - **Comando de Compilación:** `` npm ci && npm run build `` (o usa los equivalentes de `pnpm` / `yarn`)
  - **Comando de Inicio:** `` npm start ``
  - **Puerto:** `80` (necesario para servicios web)
5. Selecciona el tamaño de instancia que prefieras y da clic en **Create Web Service**.
6. Tu aplicación será compilada y desplegada. Una vez completado, recibirás una URL para acceder a tu sitio de Astro en producción, tras lo cual podrás vincular tu dominio.

## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Seenode Cloud](https://cloud.seenode.com) — Panel de Seenode
- [Documentación de Seenode](https://seenode.com/docs) — documentación completa de la plataforma
- [Guía de Astro de Seenode](https://seenode.com/docs/frameworks/javascript/astro/) — guía detallada de despliegue y resolución de problemas
- [Plantilla de Astro de Seenode](https://github.com/seenode/example-astro) — plantilla de inicio preconfigurada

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