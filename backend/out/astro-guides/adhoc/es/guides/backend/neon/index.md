---
title: Neon Postgres y Astro | Docs
source_url: https://docs.astro.build/es/guides/backend/neon
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.960666Z'
content_hash: ccb11c06b9facb1580359a535a4f0842ea80975d58b84a0c0f700c6d6f0ed31a
breadcrumbs: []
parent: null
order: 6
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.960666+00:00'
---

# Neon Postgres y Astro <a id="_top"></a>

[Neon](https://neon.tech) es una base de datos Postgres serverless totalmente gestionada. Separa el almacenamiento y el cálculo para ofrecer escalado automático, ramificación y almacenamiento sin límites.
## Agregar Neon a tu proyecto de Astro <a id="agregar-neon-a-tu-proyecto-de-astro"></a>
[Sección titulada «Agregar Neon a tu proyecto de Astro»](#agregar-neon-a-tu-proyecto-de-astro)

### Prerequesitos <a id="prerequesitos"></a>
[Sección titulada «Prerequesitos»](#prerequesitos)

- Una cuenta de [Neon](https://console.neon.tech/signup) con un proyecto creado
- Una cadena de conexión a la base de datos de Neon
- Un proyecto de Astro con [renderizado bajo demanda (SSR)](/es/guides/on-demand-rendering/) habilitado

### Configuración de entorno <a id="configuración-de-entorno"></a>
[Sección titulada «Configuración de entorno»](#configuración-de-entorno)

Para usar Neon con Astro, necesitarás establecer una variable de entorno de Neon. Crea o edita el archivo `.env` en la raíz de tu proyecto, y agrega el siguiente código, reemplazando los detalles de tu proyecto:
*.env*

```ini
NEON_DATABASE_URL="postgresql://<user>:<password>@<endpoint_hostname>.neon.tech:<port>/<dbname>?sslmode=require"
```

Para mejor soporte de TypeScript, define las variables de entorno en un archivo `src/env.d.ts`:
*src/env.d.ts*

```typescript
interface ImportMetaEnv {  readonly NEON_DATABASE_URL: string;}
interface ImportMeta {  readonly env: ImportMetaEnv;}
```
Más información sobre [variables de entorno](/es/guides/environment-variables/) y archivos `.env` en Astro.

### Instalar dependencias <a id="instalar-dependencias"></a>
[Sección titulada «Instalar dependencias»](#instalar-dependencias)

Installa el paquete `@neondatabase/serverless` para conectarse a Neon:
*Ventana de terminal*

```bash
npm install @neondatabase/serverless
```

### Crear un cliente de Neon <a id="crear-un-cliente-de-neon"></a>
[Sección titulada «Crear un cliente de Neon»](#crear-un-cliente-de-neon)

Crea un nuevo archivo `src/lib/neon.ts` con el siguiente código para inicializar tu cliente de Neon:
*src/lib/neon.ts*

```typescript
import { neon } from '@neondatabase/serverless';
export const sql = neon(import.meta.env.NEON_DATABASE_URL);
```

## Consultar tu base de datos de Neon <a id="consultar-tu-base-de-datos-de-neon"></a>
[Sección titulada «Consultar tu base de datos de Neon»](#consultar-tu-base-de-datos-de-neon)

Ahora puedes usar el cliente de Neon para consultar tu base de datos desde cualquier componente `.astro`. El siguiente ejemplo recupera la hora actual de la base de datos de Postgres:
*src/pages/index.astro*

```text
---import { sql } from '../lib/neon';
const response =  await  sql`SELECT NOW() as current_time`;const currentTime = response[0].current_time;---
<h1>Tiempo actual</h1><p>El tiempo es: {currentTime}</p>
```

## Ramificación de base de datos con Neon <a id="ramificación-de-base-de-datos-con-neon"></a>
[Sección titulada «Ramificación de base de datos con Neon»](#ramificación-de-base-de-datos-con-neon)

La característica de ramificación de Neon te permite crear copias de tu base de datos para desarrollo o pruebas. Utiliza esto en tu proyecto de Astro creando variables de entorno diferentes para cada rama:
*.env.development*

```ini
NEON_DATABASE_URL=your_development_branch_url
```

*.env.production*

```ini
NEON_DATABASE_URL=your_production_branch_url
```

## Recursos <a id="recursos"></a>
[Sección titulada «Recursos»](#recursos)

- [Documentación de Neon](https://neon.tech/docs/introduction)
- [Controlador de Neon serverless en GitHub](https://github.com/neondatabase/serverless)
- [Conecta un sitio o aplicación de Astro a Neon Postgres](https://neon.tech/docs/guides/astro)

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