---
title: API del controlador de sesión de Astro | Docs
source_url: https://docs.astro.build/es/reference/session-driver-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:52.878421Z'
content_hash: 72887efc46fcbe8899f3cfa222629c863100a5c80e2da13e9b640854b744bf89
breadcrumbs: []
parent: null
order: 192
license: null
source_type: file
extracted_at: '2026-11-30T21:39:52.878421+00:00'
---

# API del controlador de sesión de Astro <a id="_top"></a>

Las [sesiones](/es/guides/sessions/) de Astro permiten compartir datos entre solicitudes de páginas renderizadas bajo demanda. Requieren un controlador de sesión de Astro para almacenar los datos de la sesión.
## Controladores integrados <a id="controladores-integrados"></a>
[Sección titulada «Controladores integrados»](#controladores-integrados)

Astro exporta controladores de sesión integrados desde `astro/config`:
```js
import { sessionDrivers } from 'astro/config'
```

Se puede usar cualquier [controlador de unstorage](https://unstorage.unjs.io/drivers), por ejemplo:
*astro.config.mjs*

```js
import { defineConfig, sessionDrivers } from 'astro/config'
export default defineConfig({    session: {        driver: sessionDrivers.redis({            url: process.env.REDIS_URL        }),    }})
```

## Crear un controlador de sesión <a id="crear-un-controlador-de-sesión"></a>
[Sección titulada «Crear un controlador de sesión»](#crear-un-controlador-de-sesión)

Un controlador de sesión se compone de dos partes:
- La [configuración del controlador](#la-configuraci%C3%B3n-del-controlador-de-sesi%C3%B3n), que le indica a Astro qué implementación usar en tiempo de ejecución y qué configuración reenviarle
- La [implementación del controlador](#la-implementaci%C3%B3n-del-controlador-de-sesi%C3%B3n), que gestiona la lógica de almacenamiento en tiempo de ejecución

### La configuración del controlador de sesión <a id="la-configuración-del-controlador-de-sesión"></a>
[Sección titulada «La configuración del controlador de sesión»](#la-configuración-del-controlador-de-sesión)

Un `SessionDriverConfig` es un objeto que contiene un [`entrypoint`](#entrypoint) obligatorio para el tiempo de ejecución y una [`config`](#config) opcional. El método preferido para implementarlo es exportar una función que devuelva este objeto y reciba la configuración como parámetro opcional.
El siguiente ejemplo define la configuración de un controlador de memoria:
*driver/config.ts*

```ts
import type { SessionDriverConfig } from 'astro'
export interface Config {    max?: number;}
export function memoryDriver(config: Config = {}): SessionDriverConfig {    return {        entrypoint: new URL('./runtime.js', import.meta.url),        config,    }}
```

Después se registra en la configuración de Astro:
*astro.config.ts*

```ts
import { defineConfig } from 'astro/config'import { memoryDriver } from './driver/config'
export default defineConfig({    session: {        driver: memoryDriver({            max: 500        })    }})
```

#### `entrypoint` <a id="entrypoint"></a>
[Sección titulada «entrypoint»](#entrypoint)

**Tipo:** `` string | URL ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Define el punto de entrada de la [implementación del controlador](#la-implementaci%C3%B3n-del-controlador-de-sesi%C3%B3n).
#### `config` <a id="config"></a>
[Sección titulada «config»](#config)

**Tipo:** `` Record<string, any> | undefined ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Define la configuración serializable que se pasa a la [implementación del controlador](#la-implementaci%C3%B3n-del-controlador-de-sesi%C3%B3n) en tiempo de ejecución.
### La implementación del controlador de sesión <a id="la-implementación-del-controlador-de-sesión"></a>
[Sección titulada «La implementación del controlador de sesión»](#la-implementación-del-controlador-de-sesión)

Un `SessionDriver` es un objeto responsable de [almacenar](#setitem), [recuperar](#getitem) y [eliminar](#removeitem) datos al [usar sesiones en tiempo de ejecución (EN)](/es/reference/api-reference/#session) (p. ej., `context.session.set()`). Puedes implementarlo en el módulo de tu controlador de sesión exportando una función por defecto que reciba la [configuración del controlador](#config) como parámetro.
El siguiente ejemplo implementa un controlador de memoria:
*driver/runtime.ts*

```ts
import type { SessionDriver } from 'astro'import type { Config } from './config'import { LRUCache } from 'lru-cache'
export default function(config: Config): SessionDriver {    const cache = new LRUCache({ max: config.max })    return {        setItem: async (key, value) => {            cache.set(key, value)        },        getItem: async (key) => {            return cache.get(key)        },        removeItem: async (key) => {            cache.delete(key)        },    }}
```

#### `setItem()` <a id="setitem"></a>
[Sección titulada «setItem()»](#setitem)

**Tipo:** `` (key: string, value: any) => Promise<void> ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Define una función que establece los datos de la sesión por clave.
#### `getItem()` <a id="getitem"></a>
[Sección titulada «getItem()»](#getitem)

**Tipo:** `` (key: string) => Promise<any> ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Define una función que recupera los datos de la sesión por clave.
#### `removeItem()` <a id="removeitem"></a>
[Sección titulada «removeItem()»](#removeitem)

**Tipo:** `` (key: string) => Promise<void> ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Define una función que elimina los datos de la sesión por clave.
## Compatibilidad con Unstorage <a id="compatibilidad-con-unstorage"></a>
[Sección titulada «Compatibilidad con Unstorage»](#compatibilidad-con-unstorage)

Los [controladores integrados](#controladores-integrados) ofrecen los mismos controladores que Unstorage. Cuando necesites mayor personalización, puedes [crear tu propio controlador](#crear-un-controlador-de-sesi%C3%B3n) basado en cualquier [controlador de Unstorage](https://unstorage.unjs.io/drivers).
Instala el paquete `unstorage` y pasa el especificador del controlador como [entrypoint](#entrypoint):
*driver/config.ts*

```ts
import type { SessionDriverConfig } from "astro";
export function configuredRedisDriver(): SessionDriverConfig {  return {    entrypoint: "unstorage/drivers/redis",    config: {      tls: true,    },  };}
```

También puedes importar un controlador de Unstorage y envolverlo en tu propia implementación. Esto puede ser útil si quieres añadir lógica adicional al controlador o [sobrescribir la configuración en tiempo de ejecución](/es/guides/sessions/#sobrescribir-la-configuraci%C3%B3n-en-tiempo-de-ejecuci%C3%B3n).
El siguiente ejemplo implementa un controlador de Redis con un `ttl` por defecto de 7 días:
*driver/runtime.ts*

```ts
import type { SessionDriver } from "astro";import redisDriver, { type RedisOptions } from "unstorage/drivers/redis";
export default function (config: RedisOptions): SessionDriver {  const driver = redisDriver({    ...config,    ttl: config.ttl ?? 60 * 60 * 24 * 7, // 7 días por defecto  });
  return {    async getItem(key) {      return await driver.getItem(key);    },    async setItem(key, value) {      await driver.setItem?.(key, value, {});    },    async removeItem(key) {      await driver.removeItem?.(key, {});    },  };}
```
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)