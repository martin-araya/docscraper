---
title: Xata y Astro | Docs
source_url: https://docs.astro.build/es/guides/backend/xata
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.607356Z'
content_hash: 0aa595abc5f2f9c50f48728eab3156d06515e84d1c584a0ab1909e4f66af45c6
breadcrumbs: []
parent: null
order: 12
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.607356+00:00'
---

# Xata y Astro <a id="_top"></a>

[Xata](https://xata.io) es una **Plataforma de Datos sin Servidor** que combina las características de una base de datos relacional, un motor de búsqueda y un motor de análisis al exponer una única API REST consistente.
## Agregando una base de datos con Xata <a id="agregando-una-base-de-datos-con-xata"></a>
[Sección titulada «Agregando una base de datos con Xata»](#agregando-una-base-de-datos-con-xata)

### Prerequisitos <a id="prerequisitos"></a>
[Sección titulada «Prerequisitos»](#prerequisitos)

- Una cuenta de [Xata](https://app.xata.io/signin) con una base de datos creada. (Puedes usar la base de datos de ejemplo desde la UI).
- Un Token de Accesos (`XATA_API_KEY`).
- Tu URL de la base de datos.

Después de actualizar e inicializar la [CLI de Xata](https://xata.io/docs/getting-started/installation), tendrás tu token de API en tu archivo `.env` y la URL de la base de datos definida.
*.env*

```ini
Al final de la configuración, deberías tener:
``` ini title=".env"XATA_API_KEY=hash_key
# Una rama de Xata que será usada# Si no existe una rama de xata con# el mismo nombre que tu rama gitXATA_BRANCH=main
```

Y la `databaseURL` definida:
*.xatarc*

```ini
{  "databaseUrl": "https://your-database-url"}
```

### Configuración del entorno <a id="configuración-del-entorno"></a>
[Sección titulada «Configuración del entorno»](#configuración-del-entorno)

Para habilitar IntelliSense y seguridad de tipos para tus variables de entorno, edita o crea el archivo `env.d.ts` en tu directorio `src/`:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly XATA_API_KEY: string;  readonly XATA_BRANCH?: string;}
interface ImportMeta {  readonly env: ImportMetaEnv;}
```

Usando la generación de código desde la CLI de Xata y eligiendo la opción de TypeScript, se genera una instancia del SDK para ti, con tipos adaptados a tu esquema de base de datos. Además, `@xata.io/client` se agregó a tu `package.json`.
Tus variables de entorno de Xata y la URL de la base de datos fueron automáticamente extraídas por la instancia del SDK, así que no se requiere ningún trabajo adicional de configuración.
Ahora, tu proyecto debería tener la siguiente estructura:
- 

> **Directoriosrc/**

  - **xata.ts**
  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json
- **.xatarc**

## Crea tus consultas <a id="crea-tus-consultas"></a>
[Sección titulada «Crea tus consultas»](#crea-tus-consultas)

Para consultar tus posts, importa y usa la clase `XataClient` en un archivo `.astro`. El ejemplo de abajo consulta los primeros 50 posts de la base de datos de ejemplo de Xata.
*src/pages/blog/index.astro*

```text
---import { XataClient } from '../../xata';
const xata = new XataClient({  apiKey: import.meta.env.XATA_API_KEY,  branch: import.meta.env.XATA_BRANCH});
const { records } = await xata.db.Posts.getPaginated({  pagination: {    size: 50  }})---
<ul>  {records.map((post) => (    <li>{post.title}</li>  ))}</ul>
```

Es importante tener en cuenta que el SDK necesita ser generado cada vez que tu esquema cambie. Así que, evita hacer cambios a los archivos generados que crea la CLI de Xata porque una vez que el esquema se actualice, tus cambios se sobrescribirán.
## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Xata Astro Starter](https://github.com/xataio/examples/tree/main/apps/getting-started-astro)
- [Xata Docs: Guía de Inicio Rápido](https://xata.io/docs/getting-started/quickstart-astro)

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