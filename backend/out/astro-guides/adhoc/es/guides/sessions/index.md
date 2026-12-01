---
title: Sesiones | Docs
source_url: https://docs.astro.build/es/guides/sessions
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.066742Z'
content_hash: 98dd4d25ca2105c74d6ebaeb7d8f7caacdcedf5a7978f26b3c0d97632c84967f
breadcrumbs: []
parent: null
order: 155
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.066742+00:00'
---

# Sesiones <a id="_top"></a>


	**Agregado en:**
	`astro@5.7.0`
Las sesiones se utilizan para compartir datos entre solicitudes para [páginas renderizadas bajo demanda](/es/guides/on-demand-rendering/).
A diferencia de las [`cookies`](/es/guides/on-demand-rendering/#cookies), las sesiones se almacenan en el servidor, por lo que puedes guardar cantidades mayores de datos sin preocuparte por los límites de tamaño o problemas de seguridad. Son útiles para almacenar cosas como datos de usuario, carritos de compra y el estado de formularios, y funcionan sin necesidad de JavaScript del lado del cliente:
*src/components/CartButton.astro*

```text
---export const prerender = false; // No es necesario con la salida 'server'const cart = await Astro.session?.get('cart');---
<a href="/checkout">🛒 {cart?.length ?? 0} artículos</a>
```

## Configurar sesiones <a id="configurar-sesiones"></a>
[Sección titulada «Configurar sesiones»](#configurar-sesiones)

Las sesiones requieren un controlador de almacenamiento para guardar los datos de la sesión. Los adaptadores de [Node (EN)](/es/guides/integrations-guide/node/#sessions), [Cloudflare (EN)](/es/guides/integrations-guide/cloudflare/#sessions) y [Netlify (EN)](/es/guides/integrations-guide/netlify/#sessions) configuran automáticamente un controlador predeterminado para ti, pero otros adaptadores actualmente requieren que [especifiques un controlador manualmente (EN)](/es/reference/configuration-reference/#sessiondriver).
*astro.config.mjs*

```js
import { defineConfig, sessionDrivers } from 'astro/config'import vercel from '@astrojs/vercel'
export default defineConfig({  adapter: vercel(),  session: {    driver: sessionDrivers.lruCache({      max: 800,    }),  }})
```
Consulta [la opción de configuración `session` (EN)](/es/reference/configuration-reference/#session-options) para más detalles sobre cómo establecer un controlador de almacenamiento y otras opciones configurables.

### Sobrescribir la configuración en tiempo de ejecución <a id="sobrescribir-la-configuración-en-tiempo-de-ejecución"></a>
[Sección titulada «Sobrescribir la configuración en tiempo de ejecución»](#sobrescribir-la-configuración-en-tiempo-de-ejecución)

Por defecto, los controladores de sesiones se configuran en el momento de la compilación, y cualquier [variable de entorno](/es/guides/environment-variables/) utilizada se incluirá directamente en la compilación. Esto significa que no puedes sobrescribir la configuración en tiempo de ejecución.
Cuando necesites una configuración diferente (por ejemplo, para conectarte a un servicio externo), defínela en un archivo separado. Luego, usa ese archivo como el [punto de entrada del controlador](/es/reference/session-driver-reference/#entrypoint).
El siguiente ejemplo aprovecha la [compatibilidad con Unstorage](/es/reference/session-driver-reference/#compatibilidad-con-unstorage) para configurar el controlador de Redis en su propio punto de entrada:
1. Instala los paquetes [`unstorage`](https://www.npmjs.com/package/unstorage) y [`ioredis`](https://www.npmjs.com/package/ioredis):




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install unstorage ioredis ``
	

	
	
		Ventana de terminal`` pnpm add unstorage ioredis ``
	

	
	
		Ventana de terminal`` yarn add unstorage ioredis ``
2. Crea un archivo para la configuración del controlador (por ejemplo, `src/session-driver.ts`) y exporta una función por defecto que devuelva la instancia del controlador:

*src/session-driver.ts*

```ts
import type { SessionDriver } from "astro";import redisDriver from "unstorage/drivers/redis";import { REDIS_HOST, REDIS_PORT } from "astro:env/server";
export default function (): SessionDriver {  const driver = redisDriver({    host: REDIS_HOST,    port: REDIS_PORT,  });
  return {    async getItem(key) {      return await driver.getItem(key);    },    async setItem(key, value) {      await driver.setItem?.(key, value, {});    },    async removeItem(key) {      await driver.removeItem?.(key, {});    },  };}
```
3. Usa este archivo como el punto de entrada del controlador en tu configuración de Astro:

*astro.config.mjs*

```js
import { defineConfig, envField, sessionDrivers } from "astro/config";import vercel from "@astrojs/vercel";
export default defineConfig({  adapter: vercel(),  env: {    schema: {      REDIS_HOST: envField.string({        context: "server",        access: "public",        default: "localhost",      }),      REDIS_PORT: envField.number({        context: "server",        access: "public",        default: 6379,      }),    },  },  session: {    driver: {      entrypoint: new URL("./src/session-driver.ts", import.meta.url),    },  },});
```

### Deshabilitar sesiones <a id="deshabilitar-sesiones"></a>
[Sección titulada «Deshabilitar sesiones»](#deshabilitar-sesiones)


	**Agregado en:**
	`astro@7.2.0`
El runtime de sesiones se excluye automáticamente de tu bundle del servidor siempre que no se configure ningún controlador de sesiones. Configurar `` session: false `` le indica además a tu adaptador que no proporcione su controlador predeterminado, deshabilitando completamente el soporte de sesiones en tu proyecto:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  session: false,});
```

Los adaptadores que normalmente proporcionan un controlador de sesiones predeterminado (por ejemplo, [Node (EN)](/es/guides/integrations-guide/node/#sessions), [Cloudflare (EN)](/es/guides/integrations-guide/cloudflare/#sessions) y [Netlify (EN)](/es/guides/integrations-guide/netlify/#sessions)) no configurarán ninguno. Esto puede ser útil para runtimes serverless y edge, donde un bundle más pequeño reduce el tiempo de arranque en frío.
## Interactuar con los datos de la sesión <a id="interactuar-con-los-datos-de-la-sesión"></a>
[Sección titulada «Interactuar con los datos de la sesión»](#interactuar-con-los-datos-de-la-sesión)

El [objeto `session` (EN)](/es/reference/api-reference/#session) te permite interactuar con el estado de usuario almacenado (por ejemplo, añadir artículos a un carrito de compras) y con el ID de sesión (por ejemplo, eliminar la cookie del ID de sesión al cerrar sesión). El objeto está disponible como `Astro.session` en tus componentes y páginas de Astro y como el objeto `context.session` en endpoints de la API, middleware y acciones.
La sesión se genera automáticamente cuando se usa por primera vez y se puede regenerar en cualquier momento con [`session.regenerate()` (EN)](/es/reference/api-reference/#sessionregenerate) o destruir con [`session.destroy()` (EN)](/es/reference/api-reference/#sessiondestroy).
Para muchos casos de uso, solo necesitarás usar [`session.get()` (EN)](/es/reference/api-reference/#sessionget) y [`session.set()` (EN)](/es/reference/api-reference/#sessionset).
Consulta [la referencia de la API de Sesiones (EN)](/es/reference/api-reference/#session) para más detalles.
### Componentes y páginas de Astro <a id="componentes-y-páginas-de-astro"></a>
[Sección titulada «Componentes y páginas de Astro»](#componentes-y-páginas-de-astro)

En componentes y páginas `.astro`, puedes acceder al objeto de sesión a través del objeto global `Astro`. Por ejemplo, para mostrar el número de artículos en un carrito de compras:
*src/components/CartButton.astro*

```text
---export const prerender = false; // No es necesario con la salida 'server'const cart = await Astro.session?.get('cart');---
<a href="/checkout">🛒 {cart?.length ?? 0} artículos</a>
```

### Endpoints de la API <a id="endpoints-de-la-api"></a>
[Sección titulada «Endpoints de la API»](#endpoints-de-la-api)

En endpoints de la API, el objeto de sesión está disponible en el objeto `context`. Por ejemplo, para añadir un artículo a un carrito de compras:
*src/pages/api/addToCart.ts*

```ts
import type { APIContext } from "astro";
export async function POST(context: APIContext) {  const cart = await context.session?.get('cart') || [];  const data = await context.request.json();  if(!data?.item) {    return new Response('Item is required', { status: 400 });  }  cart.push(data.item);  await context.session?.set('cart', cart);  return Response.json(cart);}
```

### Acciones <a id="acciones"></a>
[Sección titulada «Acciones»](#acciones)

En acciones, el objeto de sesión está disponible en el objeto `context`. Por ejemplo, para añadir un artículo a un carrito de compras:
*src/actions/addToCart.ts*

```ts
import { defineAction } from 'astro:actions';import { z } from 'astro/zod';
export const server = {  addToCart: defineAction({    input: z.object({ productId: z.string() }),    handler: async (input, context) => {      const cart = await context.session?.get('cart');      cart.push(input.productId);      await context.session?.set('cart', cart);      return cart;    },  }),};
```

### Middleware <a id="middleware"></a>
[Sección titulada «Middleware»](#middleware)

En middleware, el objeto de sesión está disponible en el objeto `context`. Por ejemplo, para establecer la hora de la última visita en la sesión:
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';
export const onRequest = defineMiddleware(async (context, next) => {  context.session?.set('lastVisit', new Date());  return next();});
```

## Tipos de datos de la sesión <a id="tipos-de-datos-de-la-sesión"></a>
[Sección titulada «Tipos de datos de la sesión»](#tipos-de-datos-de-la-sesión)

Por defecto, los datos de la sesión no tienen tipos definidos y puedes almacenar datos arbitrarios en cualquier clave. Los valores se serializan y deserializan usando [devalue](https://github.com/Rich-Harris/devalue), que es la misma biblioteca utilizada en las colecciones de contenido y las acciones. Esto significa que los tipos compatibles son los mismos e incluyen cadenas, números, `Date`, `Map`, `Set`, `URL`, arrays y objetos simples.
Opcionalmente, puedes [definir tipos de TypeScript](/es/guides/typescript/#extender-tipos-globales) para tus datos de sesión creando un archivo `src/env.d.ts` y agregando una declaración para el tipo `App.SessionData`:
*src/env.d.ts*

```ts
declare namespace App {  interface SessionData {    user: {      id: string;      name: string;    };    cart: string[];  }}
```

Esto te permitirá acceder a los datos de la sesión con verificación de tipos y autocompletado en tu editor:
*src/components/CartButton.astro*

```ts
---const cart = await Astro.session?.get('cart');// const cart: string[] | undefined
const something = await Astro.session?.get('something');// const something: any
Astro.session?.set('user', { id: 1, name: 'Houston' });// Error: Argument of type '{ id: number; name: string }' is not assignable to parameter of type '{ id: string; name: string; }'.---
```
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)