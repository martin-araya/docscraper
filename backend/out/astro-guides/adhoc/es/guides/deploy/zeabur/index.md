---
title: Despliega tu sitio Astro en Zeabur | Docs
source_url: https://docs.astro.build/es/guides/deploy/zeabur
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.913131Z'
content_hash: 49274cd7c2692b13a99fa6c481d50ddbc9dd1ed5ca4d99772d19ee55523841e6
breadcrumbs: []
parent: null
order: 98
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.913131+00:00'
---

# Despliega tu sitio Astro en Zeabur <a id="_top"></a>

[Zeabur](https://zeabur.com) ofrece alojamiento para aplicaciones web full-stack. Los sitios de Astro se pueden alojar tanto en modo SSR o como salida estática.
Esta guía incluye instrucciones para desplegar en Zeabur a través de la interfaz de usuario de su sitio web.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Astro genera un sitio estático de forma predeterminada. No es necesaria ninguna configuración adicional para desplegar un sitio estático de Astro en Zeabur.
### Adaptador para SSR <a id="adaptador-para-ssr"></a>
[Sección titulada «Adaptador para SSR»](#adaptador-para-ssr)

Para habilitar SSR en tu proyecto de Astro y desplegar en Zeabur:
1. Instala [el adaptador `@zeabur/astro-adapter`](https://www.npmjs.com/package/@zeabur/astro-adapter) en las dependencias de tu proyecto utilizando tu gestor de paquetes preferido. Si usas npm o no estás seguro, ejecuta esto en la terminal:

*Ventana de terminal*

```bash
  npm install @zeabur/astro-adapter
```
2. Añade dos líneas nuevas al archivo de configuración de tu proyecto `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import zeabur from '@zeabur/astro-adapter/serverless';
export default defineConfig({  output: 'server',  adapter: zeabur(),});
```

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar tu sitio de Astro en Zeabur si el proyecto está guardado en GitHub.
1. Haz clic en `Create new project` en el [panel de control de Zeabur](https://dash.zeabur.com).
2. Configura la integración con GitHub e importa el repositorio.
3. Zeabur detectará automáticamente que tu proyecto es un proyecto de Astro y lo compilará usando el comando `` astro build ``.
4. Una vez completada la compilación, puedes vincular un dominio a tu sitio y visitarlo.

Una vez que tu proyecto haya sido importado y desplegado, todos los cambios posteriores enviados a las ramas generarán nuevas compilaciones.
Obtén más información en la [Guía de Despliegue](https://zeabur.com/docs/get-started/) de Zeabur.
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