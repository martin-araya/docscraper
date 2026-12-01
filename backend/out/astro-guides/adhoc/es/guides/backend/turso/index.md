---
title: Turso y Astro | Docs
source_url: https://docs.astro.build/es/guides/backend/turso
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.243624Z'
content_hash: 1237a0db29ca8e745f3fa401f34c0567b5784b3fd537685f48959e4762919951
breadcrumbs: []
parent: null
order: 11
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.243624+00:00'
---

# Turso y Astro <a id="_top"></a>

[Turso](https://turso.tech) es una base de datos distribuida construida sobre libSQL, una bifurcación de SQLite. Está optimizada para baja latencia de consultas, lo que la hace adecuada para aplicaciones globales.
## Inicializando Turso en Astro <a id="inicializando-turso-en-astro"></a>
[Sección titulada «Inicializando Turso en Astro»](#inicializando-turso-en-astro)

### Prerrequesitos <a id="prerrequesitos"></a>
[Sección titulada «Prerrequesitos»](#prerrequesitos)

- La [CLI de Turso](https://docs.turso.tech/cli/introduction) instalada y iniciada sesión
- Una base de datos [Turso](https://turso.tech) con un esquema
- URL de tu base de datos
- Un Token de Aceso

### Configura tus variables de entorno <a id="configura-tus-variables-de-entorno"></a>
[Sección titulada «Configura tus variables de entorno»](#configura-tus-variables-de-entorno)

Obtén la URL de tu base de datos utilizando el siguiente comando:
*Ventana de terminal*

```bash
turso db show <nombre-de-la-base-de-datos> --url
```

Crea un token de autenticación para la base de datos:
*Ventana de terminal*

```bash
turso db tokens create <nombre-de-la-base-de-datos>
```

Agrega la salida de ambos comandos a tu archivo `.env` en la raíz de tu proyecto. Si este archivo no existe, crea uno.
*.env*

```ini
TURSO_DATABASE_URL=libsql://...TURSO_AUTH_TOKEN=
```

### Instala LibSQL Client <a id="instala-libsql-client"></a>
[Sección titulada «Instala LibSQL Client»](#instala-libsql-client)

Instala `@libsql/client` para conectar Turso a Astro:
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
npm install @libsql/client
```

*Ventana de terminal*

```shell
pnpm add @libsql/client
```

*Ventana de terminal*

```shell
yarn add @libsql/client
```

### Inicializa un nuevo cliente <a id="inicializa-un-nuevo-cliente"></a>
[Sección titulada «Inicializa un nuevo cliente»](#inicializa-un-nuevo-cliente)

Crea un archivo `turso.ts` en la carpeta `src` e invoca `createClient`, pasándole `TURSO_DATABASE_URL` y `TURSO_AUTH_TOKEN`:
*src/turso.ts*

```ts
import { createClient } from "@libsql/client/web";
export const turso = createClient({  url: import.meta.env.TURSO_DATABASE_URL,  authToken: import.meta.env.TURSO_AUTH_TOKEN,});
```

## Consultando tu base de datos <a id="consultando-tu-base-de-datos"></a>
[Sección titulada «Consultando tu base de datos»](#consultando-tu-base-de-datos)

Para acceder a la información de tu base de datos, importa `turso` y [ejecuta una consulta SQL](https://docs.turso.tech/sdk/ts/reference#simple-query) dentro de cualquier componente `.astro`.
El siguiente ejemplo obtiene todos los `posts` de tu tabla y muestra una lista de títulos en un componente `` <BlogIndex /> ``:
*src/components/BlogIndex.astro*

```text
---import { turso } from '../turso'
const { rows } = await turso.execute('SELECT * FROM posts')---
<ul>  {rows.map((post) => (    <li>{post.title}</li>  ))}</ul>
```

### Placeholders SQL <a id="placeholders-sql"></a>
[Sección titulada «Placeholders SQL»](#placeholders-sql)

El método `execute()` puede tomar [un objeto para pasar variables a la sentencia SQL](https://docs.turso.tech/sdk/ts/reference#placeholders), como `slug` o paginación.
El siguiente ejemplo obtiene una única entrada de la tabla `posts` `WHERE` el `slug` es el valor obtenido de `Astro.params`, luego muestra el título de la publicación.
*src/pages/index.astro*

```text
---import { turso } from '../turso'
const { slug } = Astro.params
const { rows } = await turso.execute({  sql: 'SELECT * FROM posts WHERE slug = ?',  args: [slug!]})---
<h1>{rows[0].title}</h1>
```

## Recursos de Turso <a id="recursos-de-turso"></a>
[Sección titulada «Recursos de Turso»](#recursos-de-turso)

- [Docs Turso](https://docs.turso.tech)
- [Turso en GitHub](https://github.com/tursodatabase)
- [Usando Turso para servir el contenido de un blog de Astro renderizado en el servidor](https://blog.turso.tech/using-turso-to-serve-a-server-side-rendered-astro-blogs-content-58caa6188bd5)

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