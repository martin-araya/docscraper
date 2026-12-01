---
title: Monitorea tu sitio Astro con Sentry | Docs
source_url: https://docs.astro.build/es/guides/backend/sentry
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:34.699148Z'
content_hash: b5fa96ede2e4cd9f4566e09cef8b64b133b33f7c8bb81237dfcbc8f71c9d417b
breadcrumbs: []
parent: null
order: 9
license: null
source_type: file
extracted_at: '2026-11-30T21:39:34.699148+00:00'
---

# Monitorea tu sitio Astro con Sentry <a id="_top"></a>

[Sentry](https://sentry.io) ofrece un servicio completo de monitoreo de aplicaciones y seguimiento de errores diseñado para ayudar a los desarrolladores a identificar, diagnosticar y resolver problemas en tiempo real.
Lee más en nuestro blog sobre [la asociación de Astro con Sentry](https://astro.build/blog/sentry-official-monitoring-partner/) y la aplicación de barra de herramientas de desarrollo Spotlight de Sentry que trae una superposición de depuración rica a tu entorno de desarrollo de Astro. Spotlight muestra errores, trazas y contexto importante directamente en tu navegador durante el desarrollo local.
El SDK de Astro de Sentry permite la generación automática de informes de errores y datos de seguimiento en tu aplicación Astro.
## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Una lista completa de requisitos previos se puede encontrar en [la guía de Sentry para Astro](https://docs.sentry.io/platforms/javascript/guides/astro/#prerequisites).
## Instalar <a id="instalar"></a>
[Sección titulada «Instalar»](#instalar)

Sentry captura datos utilizando un SDK dentro del tiempo de ejecución de tu aplicación.
Instala el SDK ejecutando el siguiente comando para el gestor de paquetes de tu elección en la CLI de Astro:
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
npx astro add @sentry/astro
```

*Ventana de terminal*

```shell
pnpm astro add @sentry/astro
```

*Ventana de terminal*

```shell
yarn astro add @sentry/astro
```

La CLI de astro instala el paquete SDK y agrega la integración de Sentry a tu archivo `astro.config.mjs`.
## Configurar <a id="configurar"></a>
[Sección titulada «Configurar»](#configurar)

Para configurar la integración de Sentry, debes proporcionar las siguientes credenciales en tu archivo `astro.config.mjs`.
1. **Llave de cliente (DSN)** - Puedes encontrar el DSN en la configuración de tu proyecto de Sentry en *Client keys (DSN)*.
2. **Nombre de proyecto**\* - Puedes encontrar el nombre del proyecto en la configuración de tu proyecto de Sentry en *General settings*.
3. **Token de autenticación** - Puedes crear un token de autenticación en la configuración de tu organización de Sentry en *Auth tokens*.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import sentry from '@sentry/astro';
export default defineConfig({  integrations: [    sentry({      dsn: 'https://examplePublicKey@o0.ingest.sentry.io/0',      sourceMapsUploadOptions: {        project: 'proyecto-ejemplo',        authToken: process.env.SENTRY_AUTH_TOKEN,      },    }),  ],});
```

Cuando hayas configurado tus `sourceMapsUploadOptions` y añadido tu `dsn`, el SDK capturará y enviará automáticamente errores y eventos de rendimiento a Sentry.
## Prueba tu configuración <a id="prueba-tu-configuración"></a>
[Sección titulada «Prueba tu configuración»](#prueba-tu-configuración)

Agrega el siguiente elemento `<button>` a una de tus páginas `.astro`. Esto te permitirá desencadenar manualmente un error para que puedas probar el proceso de informe de errores.
*src/pages/index.astro*

```text
<button onclick="throw new Error('Esto es un error de prueba')">Tira el error de prueba</button>
```

Para ver y resolver el error registrado, inicia sesión en [sentry.io](https://sentry.io/) y abre tu proyecto.
## Más guías de servicios backend

- 
- 
	
			![](/logos/appwriteio.svg)

### [
				Appwrite
			](/es/guides/backend/appwrite/)
- 
- 
		
	
			![](/logos/axiom.svg)

### [
				Axiom
			](/es/guides/backend/axiom/)
- 
- 
		
	
			![](/logos/firebase.svg)

### [
				Firebase
			](/es/guides/backend/firebase/)
- 
- 
		
	
			![](/logos/neon.svg)

### [
				Neon
			](/es/guides/backend/neon/)
- 
- 
		
	
			![](/logos/prisma.svg)

### [
				Prisma Postgres
			](/es/guides/backend/prisma-postgres/)
- 
- 
		
	
			![](/logos/scalekit.svg)

### [
				Scalekit
			](/es/guides/backend/scalekit/)
- 
- 
		
	
			![](/logos/sentry.svg)

### [
				Sentry
			](/es/guides/backend/sentry/)
- 
- 
		
	
			![](/logos/supabase.svg)

### [
				Supabase
			](/es/guides/backend/supabase/)
- 
- 
		
	
			![](/logos/turso.svg)

### [
				Turso
			](/es/guides/backend/turso/)
- 
- 
		
	
			![](/logos/xata.svg)

### [
				Xata
			](/es/guides/backend/xata/)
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