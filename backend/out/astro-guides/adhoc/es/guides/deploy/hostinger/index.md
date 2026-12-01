---
title: Despliega tu sitio de Astro en Hostinger | Docs
source_url: https://docs.astro.build/es/guides/deploy/hostinger
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.765381Z'
content_hash: 5a32de3d3ed8efdd33b1fd567766a0cbeb92f4ae8b4f32ed504461173825c7b1
breadcrumbs: []
parent: null
order: 85
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.765381+00:00'
---

# Despliega tu sitio de Astro en Hostinger <a id="_top"></a>

[Hostinger](https://www.hostinger.com/es/) es un proveedor de alojamiento web que admite sitios estáticos y aplicaciones de Node.js.
Esta guía explica cómo desplegar proyectos de Astro tanto estáticos como renderizados en el servidor, en Hostinger utilizando [hPanel](https://www.hostinger.com/es/support/1583483-guia-completa-de-hpanel-en-hostinger/).
## Requisitos previos <a id="requisitos-previos"></a>
[Sección titulada «Requisitos previos»](#requisitos-previos)

- Una [cuenta de Hostinger](https://www.hostinger.com/es/) con un plan de alojamiento activo.

  - El despliegue de sitios estáticos es compatible con todos los planes que incluyen hPanel.
  - El despliegue renderizado en el servidor requiere un plan que admita aplicaciones de Node.js, como Business Web Hosting o Cloud Hosting.
- Un proyecto de Astro listo para desplegar.

## Despliegue de un sitio estático <a id="despliegue-de-un-sitio-estático"></a>
[Sección titulada «Despliegue de un sitio estático»](#despliegue-de-un-sitio-estático)

Los proyectos de Astro utilizan `` output: 'static' `` por defecto, por lo que no se requiere configuración adicional para desplegar un sitio estático.
Puedes subir el contenido de tu carpeta `dist/` a Hostinger utilizando el **Administrador de archivos** de hPanel o un cliente FTP.
### Subida con el Administrador de archivos <a id="subida-con-el-administrador-de-archivos"></a>
[Sección titulada «Subida con el Administrador de archivos»](#subida-con-el-administrador-de-archivos)

1. Construye tu proyecto de Astro localmente:




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npm run build ``
	

	
	
		Ventana de terminal`` pnpm build ``
	

	
	
		Ventana de terminal`` yarn build ``
2. Inicia sesión en [hPanel](https://hpanel.hostinger.com/) y abre tu sitio web.
3. Abre **Archivos** \> **Administrador de archivos** y navega hasta el directorio `public_html`.
4. Sube el contenido de tu carpeta local `dist/` a `public_html`. Puedes arrastrar y soltar los archivos, o subir un archivo comprimido y extraerlo allí mismo.
5. Visita tu dominio para confirmar que tu sitio está en línea.

### Subida por FTP <a id="subida-por-ftp"></a>
[Sección titulada «Subida por FTP»](#subida-por-ftp)

1. En hPanel, ve a **Archivos** \> **Cuentas FTP** para encontrar o crear tus credenciales de FTP.
2. Conéctate a tu cuenta de alojamiento utilizando un cliente FTP como [FileZilla](https://filezilla-project.org/).
3. Sube el contenido de tu carpeta local `dist/` al directorio `public_html` del servidor.
4. Visita tu dominio para confirmar que tu sitio está en línea.

## Despliegue renderizado en el servidor usando Node.js <a id="despliegue-renderizado-en-el-servidor-usando-nodejs"></a>
[Sección titulada «Despliegue renderizado en el servidor usando Node.js»](#despliegue-renderizado-en-el-servidor-usando-nodejs)

Para el [renderizado bajo demanda](/es/guides/on-demand-rendering/), despliega tu proyecto de Astro como una aplicación de Node.js en un plan de Hostinger que admita Node.js.
### Añadir el adaptador de Node.js <a id="añadir-el-adaptador-de-nodejs"></a>
[Sección titulada «Añadir el adaptador de Node.js»](#añadir-el-adaptador-de-nodejs)

Añade el [adaptador de Node.js (EN)](/es/guides/integrations-guide/node/) para habilitar el renderizado bajo demanda con el siguiente comando `` astro add ``:
- 
							[
								
								npm
							](#tab-panel-1-0)
						
- 
							[
								
								pnpm
							](#tab-panel-1-1)
						
- 
							[
								
								Yarn
							](#tab-panel-1-2)
						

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
Consulta la [guía del adaptador de Node.js (EN)](/es/guides/integrations-guide/node/) para obtener opciones de configuración adicionales.

Asegúrate de que tu `package.json` tenga un script `start` que ejecute el servidor compilado:
*package.json*

```json
{  "scripts": {    "start": "node ./dist/server/entry.mjs"  }}
```

### Despliegue desde un repositorio de Git <a id="despliegue-desde-un-repositorio-de-git"></a>
[Sección titulada «Despliegue desde un repositorio de Git»](#despliegue-desde-un-repositorio-de-git)

1. Sube tu proyecto de Astro a un repositorio de GitHub, GitLab o Bitbucket.
2. Inicia sesión en [hPanel](https://hpanel.hostinger.com/) y ve a **Sitios web**.
3. Añade un nuevo sitio web y selecciona la opción de aplicación **Node.js**.
4. Conecta tu proveedor de Git y selecciona tu repositorio y rama.
5. Configura los ajustes de compilación:

  - **Comando de compilación:** `` npm run build ``
  - **Comando de inicio:** `` npm run start ``
6. Selecciona una versión de Node.js que cumpla con el [requisito mínimo](/es/install-and-setup/#prerrequisitos) de Astro (Node.js 22 o posterior).
7. Inicia el despliegue. Hostinger instalará las dependencias, ejecutará tu comando de compilación e iniciará la aplicación.

### Despliegue subiendo los archivos del proyecto <a id="despliegue-subiendo-los-archivos-del-proyecto"></a>
[Sección titulada «Despliegue subiendo los archivos del proyecto»](#despliegue-subiendo-los-archivos-del-proyecto)

1. Construye tu proyecto de Astro localmente, luego sube la carpeta `dist/` generada junto con el `package.json` y el archivo de bloqueo (p. ej. `package-lock.json`).
2. En hPanel, añade un nuevo sitio web y selecciona la opción de aplicación **Node.js**.
3. Sube los archivos de tu proyecto (o un archivo `.zip`) utilizando el Administrador de archivos.
4. Configura la aplicación:

  - **Raíz de la aplicación:** la carpeta que contiene tu `package.json`.
  - **Comando de inicio:** `` npm run start ``
5. Selecciona una versión de Node.js compatible e inicia la aplicación.

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Documentación de Hostinger](https://www.hostinger.com/es/support/) — centro de ayuda oficial para hPanel, planes de alojamiento y aplicaciones de Node.js.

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