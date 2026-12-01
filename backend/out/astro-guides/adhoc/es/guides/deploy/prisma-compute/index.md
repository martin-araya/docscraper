---
title: Despliega tu sitio de Astro en Prisma Compute | Docs
source_url: https://docs.astro.build/es/guides/deploy/prisma-compute
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.936353Z'
content_hash: 1c9bea4819f44829c871290b1be94a0d928ab0d0f6a4b62be71aa6d1e2055d80
breadcrumbs: []
parent: null
order: 89
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.936353+00:00'
---

# Despliega tu sitio de Astro en Prisma Compute <a id="_top"></a>

[Prisma Compute](https://www.prisma.io/compute) es una plataforma de alojamiento para aplicaciones TypeScript que ejecuta tu sitio de Astro como un servidor, utilizando el adaptador de Node.js para servir páginas prerenderizadas y rutas renderizadas bajo demanda.
Esta guía incluye instrucciones para desplegar en Prisma Compute desde tu terminal utilizando la CLI de Prisma.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para desplegar tu sitio de Astro en Prisma Compute, necesitarás:
- Un proyecto de Astro
- Una [cuenta de Prisma Data Platform](https://console.prisma.io)
- npm o pnpm como gestor de paquetes

## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

### Adaptador <a id="adaptador"></a>
[Sección titulada «Adaptador»](#adaptador)

Prisma Compute ejecuta un proceso de servidor en lugar de alojar una carpeta de archivos. Añade [el adaptador de Node.js (EN)](/es/guides/integrations-guide/node/) con el siguiente comando `` astro add ``, incluso si todas tus páginas están prerenderizadas. Esto instalará el adaptador y lo configurará en modo `standalone` en tu archivo `astro.config.mjs` en un solo paso.
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						

*Ventana de terminal*

```shell
npx astro add node
```

*Ventana de terminal*

```shell
pnpm astro add node
```

Tus páginas siguen estando prerenderizadas de forma predeterminada, y el servidor creado por el adaptador las sirve como archivos estáticos. Para renderizar una página o un endpoint bajo demanda, [desactiva su prerenderizado](/es/guides/on-demand-rendering/#habilitar-el-renderizado-bajo-demanda).
### Prisma Composer <a id="prisma-composer"></a>
[Sección titulada «Prisma Composer»](#prisma-composer)

Un despliegue en Prisma Compute se describe mediante archivos de TypeScript que lee [Prisma Composer](https://www.prisma.io/docs/composer).
1. Instala los paquetes de Prisma Composer y la CLI de Prisma:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
				
			
	
	Ventana de terminal`` npm install @prisma/composer @prisma/composer-prisma-cloudnpm install -D prisma ``

	Ventana de terminal`` pnpm add @prisma/composer @prisma/composer-prisma-cloudpnpm add -D prisma ``
2. Crea un archivo `service.ts` en la raíz de tu proyecto que apunte al archivo de entrada del servidor compilado por Astro. Establece `` dependencies: 'external' `` para que el despliegue incluya los paquetes que importa este archivo:

*service.ts*

```ts
import node from '@prisma/composer/node';import { compute } from '@prisma/composer-prisma-cloud';
export default compute({  name: 'web',  deps: {},  build: node({    module: import.meta.url,    dir: './dist',    entry: 'server/entry.mjs',    dependencies: 'external',  }),});
```
3. Crea un archivo `module.ts` en la raíz de tu proyecto para añadir tu servicio a un proyecto de Prisma Compute. Pasa el nombre de tu proyecto (p. ej., `my-astro-site`) como primer argumento de `module()`:

*module.ts*

```ts
import { module } from '@prisma/composer';import web from './service.ts';
export default module('my-astro-site', ({ provision }) => {  provision(web);});
```
4. Crea un archivo `prisma.config.ts` en la raíz de tu proyecto. La opción `region` establece dónde se crea el proyecto en el primer despliegue. Consulta las [regiones compatibles con Prisma Compute](https://www.prisma.io/docs/compute/limitations#runtime) para ver los valores disponibles.

*prisma.config.ts*

```ts
import { defineConfig as composer } from '@prisma/composer/config';import { nodeBuild } from '@prisma/composer/node/control';import { prismaCloud, prismaState } from '@prisma/composer-prisma-cloud/control';import { definePrismaConfig } from 'prisma/config';
export default definePrismaConfig({  composer: composer({    entry: './module.ts',    extensions: [prismaCloud({ region: 'us-east-1' }), nodeBuild()],    state: prismaState(),  }),});
```
5. Añade las carpetas de estado local creadas por Prisma Composer a tu archivo `.gitignore`:

*.gitignore*

```text
/.alchemy/.prisma-composer
```

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

1. Inicia sesión en tu cuenta de Prisma Data Platform. Este comando abrirá tu navegador.




	
				
					
							[
								
								npm
							](#tab-panel-2-0)
						
							[
								
								pnpm
							](#tab-panel-2-1)
						
				
			
	
	Ventana de terminal`` npx prisma auth login ``

	Ventana de terminal`` pnpm prisma auth login ``
2. Compila tu sitio:




	
				
					
							[
								
								npm
							](#tab-panel-3-0)
						
							[
								
								pnpm
							](#tab-panel-3-1)
						
				
			
	
	Ventana de terminal`` npm run build ``

	Ventana de terminal`` pnpm run build ``
3. Despliega tu sitio:




	
				
					
							[
								
								npm
							](#tab-panel-4-0)
						
							[
								
								pnpm
							](#tab-panel-4-1)
						
				
			
	
	Ventana de terminal`` npx prisma deploy ``

	Ventana de terminal`` pnpm prisma deploy ``

	





El primer despliegue crea el proyecto. Cuando el comando finalice, mostrará la URL de tu sitio:

```text
my-astro-site└─ web   compute-service cps_abc123         https://abc123.ewr.prisma.build
```
4. Para publicar cambios, compila tu sitio y ejecuta de nuevo el comando `deploy`.

## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Guía de Prisma para desplegar un sitio de Astro en Prisma Compute](https://www.prisma.io/docs/guides/frameworks/astro)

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