---
title: Despliega tu sitio Astro en Cloudflare | Docs
source_url: https://docs.astro.build/es/guides/deploy/cloudflare
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.392502Z'
content_hash: c14534f7ac5cce4e8feb8112b3ab86d7a88ed2bb926f8f589d24e93efe6cb685
breadcrumbs: []
parent: null
order: 73
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.392502+00:00'
---

# Despliega tu sitio Astro en Cloudflare <a id="_top"></a>

Puedes desplegar aplicaciones full-stack, incluyendo recursos estáticos en el front-end y APIs en el back-end, así como sitios renderizados bajo demanda, en [Cloudflare Workers](https://developers.cloudflare.com/workers/static-assets/).
Lee más sobre el [uso del tiempo de ejecución de Cloudflare (EN)](/es/guides/integrations-guide/cloudflare/) en tu proyecto de Astro.
## Requisitos previos <a id="requisitos-previos"></a>
[Sección titulada «Requisitos previos»](#requisitos-previos)

Para empezar, necesitarás:
- Una cuenta de Cloudflare. Si aún no tienes una, puedes crear una cuenta gratuita de Cloudflare durante el proceso.

## Cloudflare Workers <a id="cloudflare-workers"></a>
[Sección titulada «Cloudflare Workers»](#cloudflare-workers)

### Cómo desplegar con Wrangler <a id="cómo-desplegar-con-wrangler"></a>
[Sección titulada «Cómo desplegar con Wrangler»](#cómo-desplegar-con-wrangler)

1. Instala la [CLI de Wrangler](https://developers.cloudflare.com/workers/wrangler/get-started/).

*Ventana de terminal*

```bash
npm install wrangler@latest --save-dev
```
2. Si tu sitio utiliza renderizado bajo demanda, instala el [adaptador `@astrojs/cloudflare` (EN)](/es/guides/integrations-guide/cloudflare/).
Esto instalará el adaptador y realizará los cambios correspondientes en tu archivo `astro.config.mjs` en un solo paso.




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npx astro add cloudflare ``
	

	
	
		Ventana de terminal`` pnpm astro add cloudflare ``
	

	
	
		Ventana de terminal`` yarn astro add cloudflare ``
3. Crea un [archivo de configuración de Wrangler](https://developers.cloudflare.com/workers/wrangler/configuration/).
Ejecutar `` astro add cloudflare `` lo creará por ti; si no estás usando el adaptador, tendrás que crearlo tú mismo.




	
				
					
							[
								
								Estático
							](#tab-panel-1-0)
						
							[
								
								SSR
							](#tab-panel-1-1)
						
				
			
	
	
	
		wrangler.jsonc`` {  "name": "my-astro-app",  "compatibility_date": "YYYY-MM-DD", // Actualiza al día en que realices el despliegue  "assets": {    "directory": "./dist",  }} ``
	

	
	
		wrangler.jsonc`` {  "main": "@astrojs/cloudflare/entrypoints/server",  "name": "my-astro-app",  "compatibility_date": "YYYY-MM-DD", // Actualiza al día en que realices el despliegue  "compatibility_flags": [    "nodejs_compat",    "global_fetch_strictly_public"  ],  "assets": {    "binding": "ASSETS",    "directory": "./dist"  },  "observability": {    "enabled": true  }} ``
4. Previsualiza tu proyecto localmente con Wrangler.
4. 

	
	Lee más sobre el [renderizado bajo demanda en Astro](/es/guides/on-demand-rendering/).

*Ventana de terminal*

```bash
npx astro build && npx wrangler dev
```
5. Despliega usando `` npx wrangler deploy ``.

*Ventana de terminal*

```bash
npx astro build && npx wrangler deploy
```

Una vez que tus recursos se hayan subido, Wrangler te proporcionará una URL de vista previa para inspeccionar tu sitio.
Lee más sobre el uso de las [APIs del tiempo de ejecución de Cloudflare (EN)](/es/guides/integrations-guide/cloudflare/) como los bindings.
### Cómo desplegar con CI/CD <a id="cómo-desplegar-con-cicd"></a>
[Sección titulada «Cómo desplegar con CI/CD»](#cómo-desplegar-con-cicd)

También puedes usar un sistema de CI/CD como [Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/) para compilar y desplegar automáticamente tu sitio al hacer push.
Si usas Workers Builds:
1. Sigue los pasos 1 al 3 de la sección de Wrangler anterior.
2. Inicia sesión en el [panel de control de Cloudflare](https://dash.cloudflare.com/) y navega hasta `` Compute > Workers & Pages ``. Selecciona `` Create application ``.
3. En la sección `` Import a repository ``, selecciona una cuenta de Git y luego el repositorio que contiene tu proyecto de Astro.
4. Configura tu proyecto con:

  - Comando de compilación: `` npx astro build ``
  - Comando de despliegue: `` npx wrangler deploy ``
5. Haz clic en `` Save and Deploy ``. Ahora puedes previsualizar tu Worker en el subdominio `workers.dev` proporcionado.

## Solución de problemas <a id="solución-de-problemas"></a>
[Sección titulada «Solución de problemas»](#solución-de-problemas)

### Comportamiento 404 <a id="comportamiento-404"></a>
[Sección titulada «Comportamiento 404»](#comportamiento-404)

Para los proyectos de Workers, necesitarás configurar `not_found_handling` si deseas servir una página 404 personalizada. Puedes leer más sobre esto en la [sección de comportamiento de enrutamiento](https://developers.cloudflare.com/workers/static-assets/#routing-behavior) de la documentación de Cloudflare.
*wrangler.jsonc*

```jsonc
{  "assets": {    "directory": "./dist",    "not_found_handling": "404-page"  }}
```

### Hidratación del lado del cliente <a id="hidratación-del-lado-del-cliente"></a>
[Sección titulada «Hidratación del lado del cliente»](#hidratación-del-lado-del-cliente)

La hidratación del lado del cliente puede fallar debido a la configuración Auto Minify de Cloudflare. Si ves el mensaje `` Hydration completed but contains mismatches `` en la consola, asegúrate de desactivar Auto Minify en la configuración de Cloudflare.
### APIs del tiempo de ejecución de Node.js <a id="apis-del-tiempo-de-ejecución-de-nodejs"></a>
[Sección titulada «APIs del tiempo de ejecución de Node.js»](#apis-del-tiempo-de-ejecución-de-nodejs)

Si estás construyendo un proyecto que utiliza renderizado bajo demanda con [el adaptador de Cloudflare (EN)](/es/guides/integrations-guide/cloudflare/) y el servidor falla al compilar con un mensaje de error como `` [Error] Could not resolve "XXXX. The package "XXXX" wasn't found on the file system but is built into node. ``:
- Esto significa que un paquete o importación que estás utilizando en el entorno del lado del servidor no es compatible con las [APIs del tiempo de ejecución de Cloudflare](https://developers.cloudflare.com/workers/runtime-apis/nodejs/).
- Si estás importando directamente una API del tiempo de ejecución de Node.js, consulta la documentación de Astro sobre la [compatibilidad con Node.js (EN)](/es/guides/integrations-guide/cloudflare/#nodejs-compatibility) en Cloudflare para ver los siguientes pasos sobre cómo resolver esto.
- Si estás importando un paquete que a su vez importa una API del tiempo de ejecución de Node.js, comunícate con el autor del paquete para ver si admite la sintaxis de importación `node:*`. Si no lo hace, es posible que debas buscar un paquete alternativo.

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