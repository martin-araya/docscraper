---
title: Despliega tu sitio de Astro en Sevalla | Docs
source_url: https://docs.astro.build/es/guides/deploy/sevalla
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:39.680814Z'
content_hash: 2ac00b89f140af2b260e55d467491420bccb6ab93bbaf07e0c7ca80a7399a00b
breadcrumbs: []
parent: null
order: 93
license: null
source_type: file
extracted_at: '2026-11-30T21:39:39.680814+00:00'
---

# Despliega tu sitio de Astro en Sevalla <a id="_top"></a>

[Sevalla](https://sevalla.com/) es una plataforma todo en uno de alojamiento y gestión para sitios estáticos, aplicaciones y bases de datos.
Esta guía detalla cómo desplegar tu proyecto de Astro en Sevalla.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

- Una [cuenta de **Sevalla**](https://sevalla.com/signup/).
- Tu proyecto de Astro subido a un [repositorio de Git público o privado compatible](https://docs.sevalla.com/applications/git/overview) (GitHub, GitLab o Bitbucket).

## Despliegue de sitios estáticos <a id="despliegue-de-sitios-estáticos"></a>
[Sección titulada «Despliegue de sitios estáticos»](#despliegue-de-sitios-estáticos)

El alojamiento de sitios estáticos de Sevalla despliega tu sitio directamente en una red global en el borde (edge network).
1. Crea un nuevo [**Static Site**](https://docs.sevalla.com/static-sites/get-started/add-a-static-site) en el panel de control de Sevalla.
2. Conecta tu repositorio de Git (GitHub, GitLab o Bitbucket).
3. Selecciona tu repositorio y rama (p. ej., `main`).
4. Configura los ajustes de compilación:

  - **Build command:** `` npm run build ``
  - **Publish directory:** `dist`
5. Haz clic en **Create Static Site** para desplegar.

## Despliegue de SSR <a id="despliegue-de-ssr"></a>
[Sección titulada «Despliegue de SSR»](#despliegue-de-ssr)

El alojamiento de aplicaciones de Sevalla admite aplicaciones full-stack. Puedes desplegar proyectos de Astro utilizando [renderizado bajo demanda](/es/guides/on-demand-rendering/) (renderizado en el servidor) a través del adaptador de Node.js.
1. Agrega el [adaptador `@astrojs/node` (EN)](/es/guides/integrations-guide/node/) a tu proyecto de Astro.

*Ventana de terminal*

```bash
npx astro add node
```
2. Configura el adaptador en `astro.config.mjs`. Establece `` mode: 'standalone' `` y asegúrate de que `` host: true `` esté configurado para que el servidor escuche en todas las direcciones (requerido para entornos en contenedores).

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  output: 'server',  adapter: node({    mode: 'standalone'  }),  server: {    host: true  }});
```
3. Asegúrate de que tu `package.json` tenga un script `start` que ejecute el servidor compilado:

*package.json*

```json
"scripts": {  "start": "node ./dist/server/entry.mjs"}
```
4. Crea una nueva [**Application**](https://docs.sevalla.com/applications/get-started/add-an-application) en el panel de control de Sevalla.
5. Conecta tu repositorio de Git.
6. Configura los ajustes de compilación:

  - **Build Method:** Sevalla detecta automáticamente los proyectos de Node.js (a través de Nixpacks).
  - **Build command:** `` npm run build ``
  - **Start command:** `` npm run start ``
7. Haz clic en **Create Application** para desplegar.

## Solución de problemas <a id="solución-de-problemas"></a>
[Sección titulada «Solución de problemas»](#solución-de-problemas)

### Fallos de compilación <a id="fallos-de-compilación"></a>
[Sección titulada «Fallos de compilación»](#fallos-de-compilación)

Revisa los [**Build Logs**](https://docs.sevalla.com/applications/runtime-logs) en el panel de control de Sevalla para ver los mensajes de error. Asegúrate de que todas las dependencias estén en `dependencies` (no en `devDependencies` si se necesitan en el runtime).
### Versión de Node <a id="versión-de-node"></a>
[Sección titulada «Versión de Node»](#versión-de-node)

Asegúrate de que la versión de Node.js seleccionada en Sevalla coincida con tu versión de desarrollo local (comprueba con `` node -v ``).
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