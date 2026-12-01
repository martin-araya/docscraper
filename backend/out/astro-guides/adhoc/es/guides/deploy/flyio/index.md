---
title: Despliega tu sitio Astro en Fly.io | Docs
source_url: https://docs.astro.build/es/guides/deploy/flyio
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.422374Z'
content_hash: d90b3ffb329c3c965794f2e642e766cecea53579009d81efdafa696d90233095
breadcrumbs: []
parent: null
order: 80
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.422374+00:00'
---

# Despliega tu sitio Astro en Fly.io <a id="_top"></a>

Puedes desplegar tu proyecto Astro en [Fly.io](https://fly.io/), una plataforma para ejecutar aplicaciones full stack y bases de datos cerca de tus usuarios.
## Configuración del Proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del Proyecto»](#configuración-del-proyecto)

Tu proyecto Astro se puede desplegar en Fly.io como un sitio estático o como un sitio renderizado en el servidor (SSR).
### Sitio Estático <a id="sitio-estático"></a>
[Sección titulada «Sitio Estático»](#sitio-estático)

Tu proyecto Astro es un sitio estático por defecto. No necesitas ninguna configuración adicional para desplegar un sitio Astro estático en Fly.io.
### Adaptador para SSR <a id="adaptador-para-ssr"></a>
[Sección titulada «Adaptador para SSR»](#adaptador-para-ssr)

Para habilitar el renderizado bajo demanda en tu proyecto Astro y desplegarlo en Fly.io, añade [el adaptador de Node.js (EN)](/es/guides/integrations-guide/node/).
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

1. [Regístrate en Fly.io](https://fly.io/docs/getting-started/log-in-to-fly/#first-time-or-no-fly-account-sign-up-for-fly) si aún no lo has hecho.
2. [Instala `flyctl`](https://fly.io/docs/hands-on/install-flyctl/), el centro de control de tu aplicación en Fly.io.
3. Ejecuta el siguiente comando en tu terminal.

`flyctl` detectará Astro automáticamente, aplicará la configuración correcta, construirá tu imagen y la desplegará en la plataforma de Fly.io.

*Ventana de terminal*

```bash
fly launch
```

## Generando tu Dockerfile de Astro <a id="generando-tu-dockerfile-de-astro"></a>
[Sección titulada «Generando tu Dockerfile de Astro»](#generando-tu-dockerfile-de-astro)

Si aún no tienes un Dockerfile, `` fly launch `` generará uno por ti, además de preparar un archivo `fly.toml`. Para las páginas renderizadas bajo demanda, este Dockerfile incluirá el comando de inicio adecuado y las variables de entorno.
Alternativamente, puedes crear tu propio Dockerfile usando el [generador de Dockerfile](https://www.npmjs.com/package/@flydotio/dockerfile) y luego ejecutar el comando `` npx dockerfile `` para aplicaciones de Node o `` bunx dockerfile `` para aplicaciones de Bun.
## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- Consulta [la documentación oficial de Fly.io](https://fly.io/docs/js/frameworks/astro/)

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