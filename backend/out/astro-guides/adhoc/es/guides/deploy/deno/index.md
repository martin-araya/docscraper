---
title: Despliega tu sitio de Astro con Deno | Docs
source_url: https://docs.astro.build/es/guides/deploy/deno
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.056563Z'
content_hash: bbe2eaef5f750977a4bc33cc16256677792c9855ba7ee337c812b93317235e28
breadcrumbs: []
parent: null
order: 75
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.056563+00:00'
---

# Despliega tu sitio de Astro con Deno <a id="_top"></a>

Puedes desplegar un sitio de Astro estático o renderizado bajo demanda utilizando Deno, ya sea en tu propio servidor o en [Deno Deploy](https://deno.com/deploy), un sistema distribuido que ejecuta JavaScript, TypeScript y WebAssembly en el edge, a nivel mundial.
Esta guía incluye instrucciones para ejecutar tu sitio de Astro en tu propio servidor con Deno y desplegarlo en Deno Deploy a través de GitHub Actions o la CLI de Deno Deploy.
## Requisitos <a id="requisitos"></a>
[Sección titulada «Requisitos»](#requisitos)

Esta guía asume que ya tienes instalado [Deno](https://deno.com/).
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto de Astro puede ser desplegado como un sitio estático o como un sitio renderizado bajo demanda.
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto de Astro es un sitio estático por defecto. No necesitas ninguna configuración adicional para desplegar un sitio estático de Astro con Deno, o en Deno Deploy.
### Adaptador para renderizado bajo demanda <a id="adaptador-para-renderizado-bajo-demanda"></a>
[Sección titulada «Adaptador para renderizado bajo demanda»](#adaptador-para-renderizado-bajo-demanda)

Para habilitar el renderizado bajo demanda en tu proyecto de Astro usando Deno, y para desplegarlo en Deno Deploy:
1. Instala [el adaptador `@deno/astro-adapter`](https://github.com/denoland/deno-astro-adapter) en las dependencias de tu proyecto utilizando tu gestor de paquetes preferido:




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install @deno/astro-adapter ``
	

	
	
		Ventana de terminal`` pnpm install @deno/astro-adapter ``
	

	
	
		Ventana de terminal`` yarn add @deno/astro-adapter ``
2. Actualiza el archivo de configuración de tu proyecto `astro.config.mjs` con los cambios a continuación.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import deno from '@deno/astro-adapter';
export default defineConfig({  output: 'server',  adapter: deno(),});
```
3. Actualiza tu script `preview` en `package.json` con el cambio a continuación.

Ahora puedes usar este comando para previsualizar localmente tu sitio de Astro en producción con Deno.




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run preview ``
	

	
	
		Ventana de terminal`` pnpm run preview ``
	

	
	
		Ventana de terminal`` yarn run preview ``

*package.json*

```json
{  "scripts": {    "dev": "astro dev",    "start": "astro dev",    "build": "astro build",    "preview": "astro preview"    "preview": "deno run --allow-net --allow-read --allow-env ./dist/server/entry.mjs"  }}
```

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes ejecutar tu sitio de Astro en tu propio servidor o desplegarlo en Deno Deploy a través de GitHub Actions o usando la CLI (interfaz de línea de comandos) de Deno Deploy.
### En tu propio servidor <a id="en-tu-propio-servidor"></a>
[Sección titulada «En tu propio servidor»](#en-tu-propio-servidor)

1. Copia tu proyecto a tu servidor.
2. Instala las dependencias del proyecto utilizando tu gestor de paquetes preferido:




	
				
					
							[
								
								npm
							](#tab-panel-2-0)
						
							[
								
								pnpm
							](#tab-panel-2-1)
						
							[
								
								Yarn
							](#tab-panel-2-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install ``
	

	
	
		Ventana de terminal`` pnpm install ``
	

	
	
		Ventana de terminal`` yarn install ``
3. Construye tu sitio de Astro con tu gestor de paquetes preferido:




	
				
					
							[
								
								npm
							](#tab-panel-3-0)
						
							[
								
								pnpm
							](#tab-panel-3-1)
						
							[
								
								Yarn
							](#tab-panel-3-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run build ``
	

	
	
		Ventana de terminal`` pnpm run build ``
	

	
	
		Ventana de terminal`` yarn run build ``
4. Inicia tu aplicación con el siguiente comando:




	
				
					
							[
								
								Estático
							](#tab-panel-4-0)
						
							[
								
								SSR
							](#tab-panel-4-1)
						
				
			
	
	
	
		Ventana de terminal`` deno run -A jsr:@std/http/file-server dist ``
	

	
	
		Ventana de terminal`` deno run -A ./dist/server/entry.mjs ``

### Despliegue con GitHub Actions <a id="despliegue-con-github-actions"></a>
[Sección titulada «Despliegue con GitHub Actions»](#despliegue-con-github-actions)

Si tu proyecto está alojado en GitHub, el [sitio web de Deno Deploy](https://dash.deno.com/) te guiará para configurar GitHub Actions y desplegar tu sitio de Astro.
1. Sube tu código a un repositorio público o privado de GitHub.
2. Inicia sesión en [Deno Deploy](https://dash.deno.com/) con tu cuenta de GitHub y haz clic en [New Project](https://dash.deno.com).
3. Selecciona tu repositorio, la rama desde la que deseas realizar el despliegue y elige el modo **GitHub Action**. (Tu sitio de Astro requiere un paso de compilación y no puede usar el modo automático.)
4. En tu proyecto de Astro, crea un nuevo archivo en `.github/workflows/deploy.yml` y pega el YAML a continuación. Este es similar al YAML proporcionado por Deno Deploy, con los pasos adicionales necesarios para tu sitio de Astro.




	
				
					
							[
								
								Estático
							](#tab-panel-5-0)
						
							[
								
								SSR
							](#tab-panel-5-1)
						
				
			
	
	
	
		.github/workflows/deploy.yml`` name: Deployon: [push] jobs:  deploy:    name: Deploy    runs-on: ubuntu-latest    permissions:      id-token: write # Necesario para la autenticación con Deno Deploy      contents: read # Necesario para clonar el repositorio     steps:      - name: Clone repository        uses: actions/checkout@v7       # ¿No usas npm? Cambia `npm ci` por `pnpm i` o `yarn install`      - name: Install dependencies        run: npm ci       # ¿No usas npm? Cambia `npm run build` por `pnpm run build` o `yarn run build`      - name: Build Astro        run: npm run build       - name: Upload to Deno Deploy        uses: denoland/deployctl@v1        with:          project: my-deno-project # TODO: reemplazar con el nombre del proyecto de Deno Deploy          entrypoint: jsr:@std/http/file-server          root: dist ``
	

	
	
		.github/workflows/deploy.yml`` name: Deployon: [push] jobs:  deploy:    name: Deploy    runs-on: ubuntu-latest    permissions:      id-token: write # Necesario para la autenticación con Deno Deploy      contents: read # Necesario para clonar el repositorio     steps:      - name: Clone repository        uses: actions/checkout@v7       # ¿No usas npm? Cambia `npm ci` por `pnpm i` o `yarn install`      - name: Install dependencies        run: npm ci       # ¿No usas npm? Cambia `npm run build` por `pnpm run build` o `yarn run build`      - name: Build Astro        run: npm run build       - name: Upload to Deno Deploy        uses: denoland/deployctl@v1        with:          project: my-deno-project # TODO: reemplazar con el nombre del proyecto de Deno Deploy          entrypoint: dist/server/entry.mjs ``
5. Después de hacer commit de este archivo YAML y subirlo a GitHub en tu rama de despliegue configurada, ¡el despliegue debería comenzar automáticamente!
Puedes seguir el progreso usando la pestaña “Actions” en la página de tu repositorio de GitHub, o en [Deno Deploy](https://dash.deno.com).

### Despliegue con la CLI <a id="despliegue-con-la-cli"></a>
[Sección titulada «Despliegue con la CLI»](#despliegue-con-la-cli)

1. Instala la [CLI de Deno Deploy](https://docs.deno.com/deploy/manual/deployctl).

*Ventana de terminal*

```bash
deno install -gArf jsr:@deno/deployctl
```
2. Construye tu sitio de Astro con tu gestor de paquetes preferido:




	
				
					
							[
								
								npm
							](#tab-panel-6-0)
						
							[
								
								pnpm
							](#tab-panel-6-1)
						
							[
								
								Yarn
							](#tab-panel-6-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run build ``
	

	
	
		Ventana de terminal`` pnpm run build ``
	

	
	
		Ventana de terminal`` yarn run build ``
3. ¡Ejecuta `deployctl` para desplegar!




	
				
					
							[
								
								Estático
							](#tab-panel-7-0)
						
							[
								
								SSR
							](#tab-panel-7-1)
						
				
			
	
	
	
		Ventana de terminal`` cd dist && deployctl deploy jsr:@std/http/file-server ``
	

	
	
		Ventana de terminal`` deployctl deploy ./dist/server/entry.mjs ``
	


	





Puedes seguir todos tus despliegues en [Deno Deploy](https://dash.deno.com).
4. (Opcional) Para simplificar la compilación y el despliegue en un solo comando, añade un script `deploy-deno` en `package.json`, adaptándolo para tu gestor de paquetes preferido.




	
				
					
							[
								
								Estático
							](#tab-panel-8-0)
						
							[
								
								SSR
							](#tab-panel-8-1)
						
				
			
	
	
	
		package.json`` {  "scripts": {    "dev": "astro dev",    "start": "astro dev",    "build": "astro build",    "preview": "astro preview",    "deno-deploy": "npm run build && cd dist && deployctl deploy jsr:@std/http/file-server"  }} ``
	

	
	
		package.json`` {  "scripts": {    "dev": "astro dev",    "start": "astro dev",    "build": "astro build",    "preview": "deno run --allow-net --allow-read --allow-env ./dist/server/entry.mjs",    "deno-deploy": "npm run build && deployctl deploy ./dist/server/entry.mjs"  }} ``
	


	





Luego puedes usar este comando para compilar y desplegar tu sitio de Astro en un solo paso.




	
				
					
							[
								
								npm
							](#tab-panel-9-0)
						
							[
								
								pnpm
							](#tab-panel-9-1)
						
							[
								
								Yarn
							](#tab-panel-9-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run deno-deploy ``
	

	
	
		Ventana de terminal`` pnpm run deno-deploy ``
	

	
	
		Ventana de terminal`` yarn run deno-deploy ``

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