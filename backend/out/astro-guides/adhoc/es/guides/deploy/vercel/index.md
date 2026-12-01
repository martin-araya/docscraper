---
title: Despliega tu sitio Astro en Vercel | Docs
source_url: https://docs.astro.build/es/guides/deploy/vercel
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.815387Z'
content_hash: 93b4847b34f1061639b22002e6bb1929e586c5d5dbebd852e9a0759527bed926
breadcrumbs: []
parent: null
order: 96
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.815387+00:00'
---

# Despliega tu sitio Astro en Vercel <a id="_top"></a>

Puedes usar [Vercel](http://vercel.com/) para desplegar un sitio Astro en su red global de borde (edge) sin ninguna configuración.
Esta guía incluye instrucciones para desplegar en Vercel a través de la interfaz del sitio web o de la CLI de Vercel.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto Astro puede desplegarse en Vercel como un sitio estático o como un sitio renderizado en el servidor.
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto Astro es un sitio estático por defecto. No necesitas ninguna configuración adicional para desplegar un sitio estático de Astro en Vercel.
### Adaptador para renderizado bajo demanda <a id="adaptador-para-renderizado-bajo-demanda"></a>
[Sección titulada «Adaptador para renderizado bajo demanda»](#adaptador-para-renderizado-bajo-demanda)

Añade [el adaptador de Vercel (EN)](/es/guides/integrations-guide/vercel/) para habilitar el [renderizado bajo demanda](/es/guides/on-demand-rendering/) en tu proyecto Astro con el siguiente comando `` astro add ``. Esto instalará el adaptador y realizará los cambios apropiados en tu archivo `astro.config.mjs` en un solo paso.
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
npx astro add vercel
```

*Ventana de terminal*

```shell
pnpm astro add vercel
```

*Ventana de terminal*

```shell
yarn astro add vercel
```
Consulta la [guía del adaptador de Vercel (EN)](/es/guides/integrations-guide/vercel/) para instalarlo manualmente en su lugar, o para ver más opciones de configuración, como desplegar el middleware de Astro de tu proyecto usando Vercel Edge Functions.

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar en Vercel a través de la interfaz del sitio web o usando la CLI (interfaz de línea de comandos) de Vercel. El proceso es el mismo para los sitios Astro estáticos y para los que usan renderizado bajo demanda.
### Despliegue desde la interfaz del sitio web <a id="despliegue-desde-la-interfaz-del-sitio-web"></a>
[Sección titulada «Despliegue desde la interfaz del sitio web»](#despliegue-desde-la-interfaz-del-sitio-web)

1. Sube tu código a tu repositorio Git en línea (GitHub, GitLab, BitBucket).
2. [Importa tu proyecto](https://vercel.com/new) en Vercel.
3. Vercel detectará Astro automáticamente y configurará los ajustes correctos.
4. ¡Tu aplicación está desplegada! (p. ej. [astro.vercel.app](https://astro.vercel.app/))

Después de que tu proyecto haya sido importado y desplegado, todos los push posteriores a ramas generarán [Preview Deployments](https://vercel.com/docs/concepts/deployments/preview-deployments) (despliegues de vista previa), y todos los cambios realizados en la rama de producción (comúnmente “main”) resultarán en un [Production Deployment](https://vercel.com/docs/concepts/deployments/environments#production) (despliegue de producción).
Aprende más sobre la [integración con Git](https://vercel.com/docs/concepts/git) de Vercel.
### Despliegue con la CLI <a id="despliegue-con-la-cli"></a>
[Sección titulada «Despliegue con la CLI»](#despliegue-con-la-cli)

1. Instala la [CLI de Vercel](https://vercel.com/cli) y ejecuta `vercel` para desplegar.




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install -g vercelvercel ``
	

	
	
		Ventana de terminal`` pnpm add -g vercelvercel ``
	

	
	
		Ventana de terminal`` yarn global add vercelvercel ``
2. Vercel detectará Astro automáticamente y configurará los ajustes correctos.
3. Cuando te pregunte `` Want to override the settings? [y/N] ``, elige `N`.
4. ¡Tu aplicación está desplegada! (p. ej. [astro.vercel.app](https://astro.vercel.app/))

### Configuración del proyecto con `vercel.json` <a id="configuración-del-proyecto-con-verceljson"></a>
[Sección titulada «Configuración del proyecto con vercel.json»](#configuración-del-proyecto-con-verceljson)

Puedes usar `vercel.json` para sobrescribir el comportamiento por defecto de Vercel y para configurar ajustes adicionales. Por ejemplo, puede que quieras añadir cabeceras a las respuestas HTTP de tus despliegues.
Aprende más sobre la [configuración de proyectos de Vercel](https://vercel.com/docs/project-configuration).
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