---
title: Despliega tu sitio Astro en Zephyr Cloud | Docs
source_url: https://docs.astro.build/es/guides/deploy/zephyr
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.534931Z'
content_hash: 7b2639a662bd4881f506f4bdb1fdfb5ad87cd31747ff9216b32e6ff65c758bb7
breadcrumbs: []
parent: null
order: 99
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.534931+00:00'
---

# Despliega tu sitio Astro en Zephyr Cloud <a id="_top"></a>

Puedes usar [Zephyr Cloud](https://zephyr-cloud.io) para desplegar un sitio de Astro con gestión inteligente de recursos, análisis detallados de compilación y soporte de primer nivel para arquitecturas de Module Federation.
Zephyr opera bajo un modelo de **Trae tu propia nube (BYOC)**, despliega en la [nube compatible](https://docs.zephyr-cloud.io/cloud) de tu elección a través de una interfaz unificada y sin dependencia de un único proveedor. Cambia de proveedor en cualquier momento sin alterar tu flujo de trabajo de despliegue.
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

### Instalación automática <a id="instalación-automática"></a>
[Sección titulada «Instalación automática»](#instalación-automática)

1. Añade la integración de Zephyr a tu proyecto de Astro con el siguiente comando. Esto instalará la integración y actualizará tu archivo `astro.config.mjs` automáticamente:




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npx with-zephyr@latest ``
	

	
	
		Ventana de terminal`` pnpm dlx with-zephyr@latest ``
	

	
	
		Ventana de terminal`` yarn dlx with-zephyr@latest ``
2. Compila y despliega tu sitio Astro:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run build ``
	

	
	
		Ventana de terminal`` pnpm run build ``
	

	
	
		Ventana de terminal`` yarn run build ``
3. ¡Tu aplicación ya está desplegada! Zephyr te proporcionará una URL de despliegue y análisis detallados de la compilación.

### Instalación manual <a id="instalación-manual"></a>
[Sección titulada «Instalación manual»](#instalación-manual)

1. Instala la integración de Zephyr para Astro:




	
				
					
							[
								
								npm
							](#tab-panel-2-0)
						
							[
								
								pnpm
							](#tab-panel-2-1)
						
							[
								
								Yarn
							](#tab-panel-2-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install zephyr-astro-integration ``
	

	
	
		Ventana de terminal`` pnpm add zephyr-astro-integration ``
	

	
	
		Ventana de terminal`` yarn add zephyr-astro-integration ``
2. Añade la integración a tu archivo `astro.config.mjs`:

```js
import { defineConfig } from 'astro/config';import { withZephyr } from 'zephyr-astro-integration';
export default defineConfig({  integrations: [    withZephyr(),  ],});
```
3. Compila y despliega tu sitio Astro:




	
				
					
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
4. ¡Tu aplicación ya está desplegada! Zephyr te proporcionará una URL de despliegue y análisis detallados de la compilación.

### Más detalles <a id="más-detalles"></a>
[Sección titulada «Más detalles»](#más-detalles)

Para obtener información más detallada, consulta la [documentación de Zephyr Cloud sobre despliegues con Astro](https://docs.zephyr-cloud.io/meta-frameworks/astro).
## Qué ocurre durante el despliegue <a id="qué-ocurre-durante-el-despliegue"></a>
[Sección titulada «Qué ocurre durante el despliegue»](#qué-ocurre-durante-el-despliegue)

Cuando compilas tu sitio Astro con la integración de Zephyr, se lleva a cabo el siguiente proceso:
1. **Extracción del contexto de compilación**: Zephyr captura la información de Git (commit, rama, autor) y los metadatos del paquete
2. **Hashing de recursos**: A todos los resultados de la compilación se les asigna un hash mediante SHA-256 para un almacenamiento direccionable por contenido
3. **Detección de deltas**: Zephyr consulta el edge de la CDN para identificar qué recursos ya existen
4. **Subida optimizada**: Solo se suben los recursos nuevos o modificados
5. **Creación de instantánea**: Se crea una instantánea de despliegue inmutable con todas las referencias a los recursos
6. **Subida de analíticas**: Las estadísticas de compilación, los gráficos de módulos y la información de dependencias se envían al panel de control
7. **Despliegue en la CDN**: Los recursos se publican en tu CDN configurada con cabeceras de caché permanentes

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Documentación de Zephyr Cloud](https://docs.zephyr-cloud.io)
- [Integración de Zephyr con Astro en GitHub](https://github.com/ZephyrCloudIO/zephyr-packages/tree/main/libs/zephyr-astro-integration)
- [Plataforma Zephyr Cloud](https://zephyr-cloud.io)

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