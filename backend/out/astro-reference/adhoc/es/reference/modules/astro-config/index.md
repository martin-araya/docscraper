---
title: Referencia de la API de importaciones de configuración | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-config
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:55.904895Z'
content_hash: 62afe17eb46a2fbcc649676eb77929be1ea1eb1bd309bb1014890bc5ea28f6de
breadcrumbs: []
parent: null
order: 179
license: null
source_type: file
extracted_at: '2026-11-30T21:39:55.904895+00:00'
---

# Referencia de la API de importaciones de configuración <a id="_top"></a>


	**Agregado en:**
	`astro@5.7.0`
Este módulo virtual `astro:config` expone una versión serializable, tipada y no exhaustiva de la configuración de Astro. Hay dos submódulos para acceder a diferentes subconjuntos de tus valores de configuración: [`/client`](#importaciones-desde-astroconfigclient) y [`/server`](#importaciones-desde-astroconfigserver).
Todos los valores de configuración disponibles pueden accederse desde `astro:config/server`. Sin embargo, para el código ejecutado en el cliente, solo estarán disponibles aquellos valores expuestos por `astro:config/client`. Esto protege tu información haciendo que solo algunos datos estén disponibles en el cliente.
## Importaciones desde `astro:config/client` <a id="importaciones-desde-astroconfigclient"></a>
[Sección titulada «Importaciones desde astro:config/client»](#importaciones-desde-astroconfigclient)

Las siguientes funciones auxiliares se importan desde el directorio `client` del módulo de configuración virtual.
```js
import {  i18n,  trailingSlash,  base,  build,  site,  compressHTML,} from "astro:config/client";
```

Usa este submódulo para código del lado del cliente:
*src/utils.js*

```js
import { trailingSlash } from "astro:config/client";
function addForwardSlash(path) {  if (trailingSlash === "always") {    return path.endsWith("/") ? path : path + "/";  } else {    return path;  }}
```

Consulta más sobre las importaciones de configuración disponibles desde `astro:config/client`:
- [`i18n` (EN)](/es/reference/configuration-reference/#i18n)
- [`trailingSlash` (EN)](/es/reference/configuration-reference/#trailingslash)
- [`base` (EN)](/es/reference/configuration-reference/#base)
- [`build.format` (EN)](/es/reference/configuration-reference/#buildformat)
- [`site` (EN)](/es/reference/configuration-reference/#site)
- [`compressHTML` (EN)](/es/reference/configuration-reference/#compresshtml)

## Importaciones desde `astro:config/server` <a id="importaciones-desde-astroconfigserver"></a>
[Sección titulada «Importaciones desde astro:config/server»](#importaciones-desde-astroconfigserver)

Las siguientes funciones auxiliares se importan desde el directorio `server` del módulo de configuración virtual.
```js
import {  i18n,  trailingSlash,  base,  build,  site,  srcDir,  cacheDir,  outDir,  publicDir,  root,  compressHTML,} from "astro:config/server";
```

Estas importaciones incluyen todo lo disponible desde `astro:config/client` así como información adicional sensible sobre la configuración de tu sistema de archivos que no es seguro exponer al cliente.
Usa este submódulo para código del lado del servidor:
*astro.config.mjs*

```js
import { integration } from "./integration.mjs";
export default defineConfig({    integrations: [      integration(),    ]});
```

*integration.mjs*

```js
import { outDir } from "astro:config/server";import { writeFileSync } from "node:fs";import { fileURLToPath } from "node:url";
export default function() {  return {    name: "internal-integration",    hooks: {      "astro:build:done": () => {        let file = new URL("result.json", outDir);        // generar datos de alguna operación        let data = JSON.stringify([]);        writeFileSync(fileURLToPath(file), data, "utf-8");      }    }  }}
```

Consulta más sobre las importaciones de configuración disponibles desde `astro:config/server`:
- [`i18n` (EN)](/es/reference/configuration-reference/#i18n)
- [`trailingSlash` (EN)](/es/reference/configuration-reference/#trailingslash)
- [`base` (EN)](/es/reference/configuration-reference/#base)
- [`build.format` (EN)](/es/reference/configuration-reference/#buildformat)
- [`build.client` (EN)](/es/reference/configuration-reference/#buildclient)
- [`build.server` (EN)](/es/reference/configuration-reference/#buildserver)
- [`build.assetsPrefix` (EN)](/es/reference/configuration-reference/#buildassetsprefix)
- [`site` (EN)](/es/reference/configuration-reference/#site)
- [`srcDir` (EN)](/es/reference/configuration-reference/#srcdir)
- [`cacheDir` (EN)](/es/reference/configuration-reference/#cachedir)
- [`outDir` (EN)](/es/reference/configuration-reference/#outdir)
- [`publicDir` (EN)](/es/reference/configuration-reference/#publicdir)
- [`root` (EN)](/es/reference/configuration-reference/#root)
- [`compressHTML` (EN)](/es/reference/configuration-reference/#compresshtml)

## Importaciones desde `astro/config` <a id="importaciones-desde-astroconfig"></a>
[Sección titulada «Importaciones desde astro/config»](#importaciones-desde-astroconfig)

Las siguientes funciones auxiliares se importan desde el módulo de configuración estándar:
```js
import {  defineConfig,  envField,  fontProviders,  getViteConfig,  memoryCache,  logHandlers,  mergeConfig,  passthroughImageService,  sessionDrivers,  sharpImageService,  validateConfig,} from "astro/config";
```

### `defineConfig()` <a id="defineconfig"></a>
[Sección titulada «defineConfig()»](#defineconfig)

**Tipo:** `` (config: AstroUserConfig) => AstroUserConfig ``
Configura tu proyecto con seguridad de tipos [en un archivo de configuración de Astro compatible](/es/guides/configuring-astro/#el-archivo-de-configuraci%C3%B3n-de-astro).
### `envField` <a id="envfield"></a>
[Sección titulada «envField»](#envfield)

**Tipo:** `object`

	**Agregado en:**
	`astro@5.0.0`
	
	

Describe los tipos de datos admitidos al [definir variables de entorno (EN)](/es/reference/configuration-reference/#envschema).
Cada tipo de datos debe definir el [tipo de variable](/es/guides/environment-variables/#tipos-de-variables) con `context` (`"client"` o `"server"`) y `access` (`"secret"` o `"public"`). Además, puedes definir un valor `default`, especificar si la variable es `optional` (por defecto `false`), y algunos tipos de datos proporcionan métodos de validación opcionales.
Aprende más sobre el [uso de variables de entorno con seguridad de tipos](/es/guides/environment-variables/#variables-de-entorno-con-seguridad-de-tipos) en tu proyecto de Astro.
#### `envField.string()` <a id="envfieldstring"></a>
[Sección titulada «envField.string()»](#envfieldstring)

**Tipo:** `` (options: StringFieldInput) => StringField ``
Define una variable de entorno de tipo string. Puedes realizar [validación de strings con Zod](https://zod.dev/api#strings) usando las siguientes propiedades: `max`, `min`, `length`, `url`, `includes`, `startsWith` y `endsWith`.
El siguiente ejemplo define la estructura esperada para una variable de entorno que almacena una URL de API:
*astro.config.mjs*

```js
import { defineConfig, envField } from "astro/config";
export default defineConfig({  env: {    schema: {      API_URL: envField.string({        context: "client",        access: "public",        optional: false,        default: "",        min: 12,        url: true,        includes: "astro",        startsWith: "https",      }),    }  }})
```

#### `envField.number()` <a id="envfieldnumber"></a>
[Sección titulada «envField.number()»](#envfieldnumber)

**Tipo:** `` (options: NumberFieldInput) => NumberField ``
Define una variable de entorno de tipo numérico. Puedes realizar [validación de números con Zod](https://zod.dev/api#numbers) usando las siguientes propiedades: `gt`, `lt`, `min`, `max` e `int`.
El siguiente ejemplo define la estructura esperada para una variable de entorno que almacena un puerto de API:
*astro.config.mjs*

```js
import { defineConfig, envField } from "astro/config";
export default defineConfig({  env: {    schema: {      API_PORT: envField.number({        context: "server",        access: "public",        optional: true,        default: 4321,        min: 2,        int: true,      }),    }  }})
```

#### `envField.boolean()` <a id="envfieldboolean"></a>
[Sección titulada «envField.boolean()»](#envfieldboolean)

**Tipo:** `` (options: BooleanFieldInput) => BooleanField ``
Define una variable de entorno de tipo booleano.
El siguiente ejemplo define la estructura esperada para una variable de entorno que almacena si las analíticas están habilitadas:
*astro.config.mjs*

```js
import { defineConfig, envField } from "astro/config";
export default defineConfig({  env: {    schema: {      ANALYTICS_ENABLED: envField.boolean({        context: "client",        access: "public",        optional: true,        default: true,      }),    }  }})
```

#### `envField.enum()` <a id="envfieldenum"></a>
[Sección titulada «envField.enum()»](#envfieldenum)

**Tipo:** `` (options: EnumFieldInput<T>) => EnumField ``
Define una variable de entorno de tipo enum proporcionando los `values` permitidos como un array.
El siguiente ejemplo define la estructura esperada para una variable de entorno que almacena el modo de depuración configurado:
*astro.config.mjs*

```js
import { defineConfig, envField } from "astro/config";
export default defineConfig({  env: {    schema: {      DEBUG_MODE: envField.enum({        context: "server",        access: "public",        values: ['info', 'warnings', 'errors'], // requerido        optional: true,        default: 'errors',      }),    }  }})
```

### `fontProviders` <a id="fontproviders"></a>
[Sección titulada «fontProviders»](#fontproviders)

**Tipo:** `object`

	**Agregado en:**
	`astro@6.0.0`
	
	

Describe el [proveedor integrado (EN)](/es/reference/font-provider-reference/#built-in-providers) utilizado [para recuperar la fuente configurada (EN)](/es/reference/configuration-reference/#fontprovider).
### `getViteConfig()` <a id="getviteconfig"></a>
[Sección titulada «getViteConfig()»](#getviteconfig)

**Tipo:** `` (userViteConfig: ViteUserConfig, inlineAstroConfig?: AstroInlineConfig) => ViteUserConfigFn ``
Recupera la configuración de Vite a utilizar fusionando un objeto de configuración personalizado de Vite y un objeto de configuración opcional de Astro. Esto es útil [para configurar Vitest para pruebas](/es/guides/testing/#vitest).
### `memoryCache()` <a id="memorycache"></a>
[Sección titulada «memoryCache()»](#memorycache)

**Tipo:** `` (config?: MemoryCacheProviderOptions) => CacheProviderConfig<MemoryCacheProviderOptions> ``
Consulta [`memoryCache()` en la referencia de proveedores de caché (EN)](/es/reference/cache-provider-reference/#built-in-memory-cache-provider).
### `logHandlers` <a id="loghandlers"></a>
[Sección titulada «logHandlers»](#loghandlers)

**Tipo:** `object`

	**Agregado en:**
	`astro@7.0.0`
	
	

Describe los [manejadores de logs integrados disponibles (EN)](/es/reference/logger-reference/#built-in-loggers) que se pueden usar para [configurar un logger (EN)](/es/reference/configuration-reference/#logger-options) en tu configuración de Astro.
### `mergeConfig()` <a id="mergeconfig"></a>
[Sección titulada «mergeConfig()»](#mergeconfig)

Consulta [`mergeConfig()` en la referencia de la API programática (EN)](/es/reference/programmatic-reference/#mergeconfig).
### `passthroughImageService()` <a id="passthroughimageservice"></a>
[Sección titulada «passthroughImageService()»](#passthroughimageservice)

**Tipo:** `` () => ImageServiceConfig ``
Recupera un servicio de imágenes no-op. Esto es útil cuando tu adaptador no es compatible con la optimización de imágenes Sharp integrada de Astro y deseas [usar los componentes `` <Image /> `` y `` <Picture /> ``](/es/guides/images/#componentes-astro-para-im%C3%A1genes).
El siguiente ejemplo define `passthroughImageService()` como servicio de imágenes en el archivo de configuración de Astro para evitar el procesamiento de imágenes de Sharp:
*astro.config.mjs*

```js
import { defineConfig, passthroughImageService } from "astro/config";
export default defineConfig({  image: {    service: passthroughImageService()  }});
```
Aprende más sobre cómo [configurar un servicio de paso a través no-op](/es/guides/images/#configurar-un-servicio-de-paso-a-trav%C3%A9s-no-op).

### `sessionDrivers` <a id="sessiondrivers"></a>
[Sección titulada «sessionDrivers»](#sessiondrivers)

**Tipo:** `object`

	**Agregado en:**
	`astro@5.7.0`
	
	

Describe el [controlador integrado](/es/reference/session-driver-reference/#controladores-integrados) utilizado [para el almacenamiento de sesiones (EN)](/es/reference/configuration-reference/#session-options).
El siguiente ejemplo configura el controlador de Redis para habilitar las sesiones:
*astro.config.mjs*

```js
import { defineConfig, sessionDrivers } from "astro/config";
export default defineConfig({  session: {    driver: sessionDrivers.redis({      url: process.env.REDIS_URL    }),  }})
```
Aprende más sobre [el uso de sesiones](/es/guides/sessions/) en tu proyecto de Astro.

### `sharpImageService()` <a id="sharpimageservice"></a>
[Sección titulada «sharpImageService()»](#sharpimageservice)

**Tipo:** `` (config?: SharpImageServiceConfig) => ImageServiceConfig ``

	**Agregado en:**
	`astro@2.4.1`
	
	

Recupera el servicio Sharp utilizado para procesar los assets de imagen de Astro. Esto toma un objeto opcional que describe las [opciones de configuración para Sharp (EN)](/es/reference/configuration-reference/#imageservice).
### `validateConfig()` <a id="validateconfig"></a>
[Sección titulada «validateConfig()»](#validateconfig)

Consulta [`validateConfig()` en la referencia de la API programática (EN)](/es/reference/programmatic-reference/#validateconfig).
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