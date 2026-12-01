---
title: Despliega tu sitio Astro en Azion | Docs
source_url: https://docs.astro.build/es/guides/deploy/azion
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.988541Z'
content_hash: e6a4dab7a61082cad934dedf8e906ab6225e4120040c5cd69372e27050b78c76
breadcrumbs: []
parent: null
order: 69
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.988541+00:00'
---

# Despliega tu sitio Astro en Azion <a id="_top"></a>

Puedes desplegar tu proyecto Astro en [Azion](https://console.azion.com/), una plataforma para que los desarrolladores frontend colaboren y desplieguen sitios web estáticos (JAMstack) y SSR.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para comenzar, necesitarás:
- Una [cuenta de Azion](https://www.azion.com/). Si no tienes una, puedes registrarte para obtener una cuenta gratuita.
- El código de tu aplicación almacenado en un repositorio de [GitHub](https://github.com/).
- [Azion CLI](https://www.azion.com/en/documentation/products/azion-cli/overview/) instalado para una configuración y despliegue de proyectos más rápidos.

## Cómo desplegar a través del panel de la consola de Azion <a id="cómo-desplegar-a-través-del-panel-de-la-consola-de-azion"></a>
[Sección titulada «Cómo desplegar a través del panel de la consola de Azion»](#cómo-desplegar-a-través-del-panel-de-la-consola-de-azion)

Para comenzar a construir, sigue estos pasos:
1. Accede a la [Consola de Azion](https://console.azion.com).
2. En la página de inicio, haz clic en el botón **+ Crear**.

  - Esto abre un modal con las opciones para crear nuevas aplicaciones y recursos.
3. Selecciona la opción **Importar desde GitHub** y haz clic en la tarjeta.

  - Esta acción abre la página de configuración.
4. Conecta tu cuenta de Azion con GitHub.

  - Aparecerá una ventana emergente solicitando autorización.
5. Selecciona el repositorio que deseas importar desde GitHub.
6. Configura los ajustes de construcción:

  - **Preajuste de framework:** Selecciona el framework apropiado (por ejemplo, `Astro`).
  - **Directorio raíz:** Se refiere al directorio en el que se encuentra tu código. Tu código debe estar ubicado en el directorio raíz, no en un subdirectorio. Aparece un símbolo ./ en este campo, lo que indica que es un directorio raíz.
  - **Comando de instalación:** el comando que compila tu configuración para construir para producción. Los comandos de construcción se ejecutan a través de scripts. Por ejemplo: npm run build o npm install para un paquete NPM.
7. Haz clic en **Guardar y desplegar**.
8. Monitorea el despliegue usando **Métricas en tiempo real de Azion** y verifica que tu sitio esté en vivo en el borde.

## Cómo desplegar un sitio estático usando Azion CLI <a id="cómo-desplegar-un-sitio-estático-usando-azion-cli"></a>
[Sección titulada «Cómo desplegar un sitio estático usando Azion CLI»](#cómo-desplegar-un-sitio-estático-usando-azion-cli)

1. **Instala Azion CLI:**

  - Descarga e instala [Azion CLI](https://www.azion.com/en/documentation/products/azion-cli/overview/) para una gestión y despliegue más sencillos.
2. **Autentica la CLI:**

  - Ejecuta el siguiente comando para autenticar tu CLI con tu cuenta de Azion.

*Ventana de terminal*

```bash
azion login
```
3. **Configura tu aplicación:**

  - Usa los siguientes comandos para inicializar y configurar tu proyecto:

*Ventana de terminal*

```bash
azion init
```
4. **Construye tu proyecto Astro:**

  - Ejecuta tu comando de construcción localmente:

*Ventana de terminal*

```bash
azion build
```
5. **Despliega tus archivos estáticos:**

  - Despliega tus archivos estáticos usando Azion CLI:

*Ventana de terminal*

```bash
azion deploy
```

Esta guía proporciona una visión general del despliegue de aplicaciones estáticas.
## Habilitar el desarrollo local usando Azion CLI <a id="habilitar-el-desarrollo-local-usando-azion-cli"></a>
[Sección titulada «Habilitar el desarrollo local usando Azion CLI»](#habilitar-el-desarrollo-local-usando-azion-cli)

Para que la vista previa funcione, debes ejecutar el siguiente comando:
*Ventana de terminal*

```bash
azion dev
```

Una vez que hayas inicializado el servidor de desarrollo local, la aplicación pasa por el proceso `build`.
*Ventana de terminal*

```bash
Construyendo tu aplicación Edge. Este proceso puede tardar unos minutosEjecutando el comando del paso de construcción:...
```

Luego, cuando la construcción esté completa, se solicita el acceso a la aplicación:
*Ventana de terminal*

```bash
[Azion Bundler] [Servidor] › ✔ éxito Función ejecutándose en el puerto http://localhost:3000
```

## Solución de problemas <a id="solución-de-problemas"></a>
[Sección titulada «Solución de problemas»](#solución-de-problemas)

### APIs de tiempo de ejecución de Node.js <a id="apis-de-tiempo-de-ejecución-de-nodejs"></a>
[Sección titulada «APIs de tiempo de ejecución de Node.js»](#apis-de-tiempo-de-ejecución-de-nodejs)

Un proyecto que utiliza un paquete NPM falla en la construcción con un mensaje de error como `` [Error] Could not resolve "XXXX. The package "XXXX" wasn't found on the file system but is built into node.": ``
Esto significa que un paquete o importación que estás utilizando no es compatible con las APIs de tiempo de ejecución de Azion.
Si estás importando directamente una API de tiempo de ejecución de Node.js, consulta la [compatibilidad de Azion Node.js](https://www.azion.com/en/documentation/products/azion-edge-runtime/compatibility/node/) para obtener más información sobre cómo resolver esto.
Si estás importando un paquete que importa una API de tiempo de ejecución de Node.js, consulta con el autor del paquete para ver si admite la sintaxis de importación `node:*`. Si no lo hacen, es posible que necesites encontrar un paquete alternativo.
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