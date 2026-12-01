---
title: '@astrojs/preact | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/preact
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.897456Z'
content_hash: 2baffdd8e217ffbd5c716d5edc372829245769d7f59084151416133d92db7e06
breadcrumbs: []
parent: null
order: 119
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.897456+00:00'
---

# @astrojs/
					preact <a id="_top"></a>
v6.1.6
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/preact/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/preact)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/preact/CHANGELOG.md)

Esta **integración de Astro** permite el renderizado y la hidratación del lado del cliente para tus componentes de [Preact](https://preactjs.com/).
## ¿Por qué Preact? <a id="por-qué-preact"></a>
[Sección titulada «¿Por qué Preact?»](#por-qué-preact)

Preact es una biblioteca que te permite construir componentes de UI interactivos para la web. Si deseas crear funciones interactivas en tu sitio usando JavaScript, es posible que prefieras usar su formato de componentes en lugar de utilizar las API del navegador directamente.
Preact también es una excelente opción si has utilizado React anteriormente. Preact proporciona la misma API que React, pero en un paquete mucho más pequeño de 3kB. Incluso admite la renderización de muchos componentes de React mediante la opción de configuración `compat` (ver a continuación).
**¿Quieres aprender más sobre Preact antes de usar esta integración?**  

Echa un vistazo a [“Aprende Preact”](https://preactjs.com/tutorial), un tutorial interactivo en su sitio web.
## Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

Astro incluye un comando `` astro add `` para automatizar la configuración de las integraciones oficiales. Si lo prefieres, puedes [instalar las integraciones manualmente](#instalaci%C3%B3n-manual) en su lugar.
Para instalar `@astrojs/preact`, ejecuta lo siguiente desde el directorio de tu proyecto y sigue las instrucciones:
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

```sh
npx astro add preact
```

*Ventana de terminal*

```sh
pnpm astro add preact
```

*Ventana de terminal*

```sh
yarn astro add preact
```

Si tienes algún problema, [no dudes en reportarlo en GitHub](https://github.com/withastro/astro/issues) e intenta seguir los pasos de instalación manual que aparecen a continuación.
### Instalación manual <a id="instalación-manual"></a>
[Sección titulada «Instalación manual»](#instalación-manual)

Primero, instala el paquete `@astrojs/preact`:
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

```sh
npm install @astrojs/preact
```

*Ventana de terminal*

```sh
pnpm add @astrojs/preact
```

*Ventana de terminal*

```sh
yarn add @astrojs/preact
```

La mayoría de los gestores de paquetes también instalarán las dependencias de pares asociadas. Si ves una advertencia como `` Cannot find package 'preact' `` (o similar) al iniciar Astro, tendrás que instalar Preact:
- 
							[
								
								npm
							](#tab-panel-2-0)
						
- 
							[
								
								pnpm
							](#tab-panel-2-1)
						
- 
							[
								
								Yarn
							](#tab-panel-2-2)
						

*Ventana de terminal*

```sh
npm install preact
```

*Ventana de terminal*

```sh
pnpm add preact
```

*Ventana de terminal*

```sh
yarn add preact
```

Luego, aplica la integración a tu archivo `astro.config.*` usando la propiedad `integrations`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';
export default defineConfig({  // ...  integrations: [preact()],});
```

Y agrega el siguiente código al archivo `tsconfig.json`.
*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"],  "compilerOptions": {    "jsx": "react-jsx",    "jsxImportSource": "preact"  }}
```

## Uso <a id="uso"></a>
[Sección titulada «Uso»](#uso)

Para usar tu primer componente de Preact en Astro, dirígete a nuestra [documentación de frameworks de UI](/es/guides/framework-components/#uso-de-componentes-de-frameworks). Explorarás:
- 📦 cómo se cargan los componentes del framework,
- 💧 opciones de hidratación del lado del cliente y
- 🤝 oportunidades para mezclar y anidar frameworks

También consulta nuestra Documentación de integraciones de Astro para obtener más información sobre las integraciones.
## Configuración <a id="configuración"></a>
[Sección titulada «Configuración»](#configuración)

La integración de Preact en Astro maneja cómo se renderizan los componentes de Preact y tiene sus propias opciones. Cámbialas en el archivo `astro.config.mjs` que es donde residen los ajustes de integración de tu proyecto.
Para un uso básico, no necesitas configurar la integración de Preact.
### `compat` <a id="compat"></a>
[Sección titulada «compat»](#compat)

**Tipo:** `boolean`

	**Agregado en:**
	`@astrojs/preact@0.3.0`
	
	

Puedes habilitar `preact/compat`, la capa de compatibilidad de Preact para renderizar componentes de React sin necesidad de instalar o enviar las bibliotecas más pesadas de React a los navegadores web de tus usuarios.
Para hacerlo, pasa un objeto a la integración de Preact y establece `` compat: true ``.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';
export default defineConfig({  integrations: [preact({ compat: true })],});
```

Con la opción `compat` habilitada, la integración de Preact renderizará tanto componentes de React como componentes de Preact en tu proyecto y también te permitirá importar componentes de React dentro de componentes de Preact. Lee más en [“Cambiarse a Preact (desde React)”](https://preactjs.com/guide/v10/switching-to-preact) en el sitio web de Preact.
Al importar bibliotecas de componentes de React, para intercambiar las dependencias de `react` y `react-dom` por `preact/compat`, puedes usar [`overrides`](https://docs.npmjs.com/cli/v8/configuring-npm/package-json#overrides) para lograrlo.
*package.json*

```json
{  "overrides": {    "react": "npm:@preact/compat@latest",    "react-dom": "npm:@preact/compat@latest"  }}
```

Consulta la documentación de [overrides de `pnpm`](https://pnpm.io/package_json#pnpmoverrides) y [resolutions de `yarn`](https://yarnpkg.com/configuration/manifest#resolutions) para sus respectivas características de sobrescritura.
### `babel` <a id="babel"></a>
[Sección titulada «babel»](#babel)

**Tipo:** [`BabelOptions`](https://github.com/preactjs/preset-vite#babel-configuration)

	**Agregado en:**
	`@astrojs/preact@5.1.0`
	
	

Puedes pasar [opciones de configuración de Babel](https://babeljs.io/docs/options) adicionales al plugin de Vite para Preact. Esto te permite personalizar la transformación de Babel aplicada a tus componentes de Preact.
Por ejemplo, la siguiente configuración le indica a Babel que cargue `.babelrc` al procesar tus componentes de Preact:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';
export default defineConfig({  integrations: [    preact({      babel: {        babelrc: true,      },    }),  ],});
```

### `devtools` <a id="devtools"></a>
[Sección titulada «devtools»](#devtools)

**Tipo:** `boolean`

	**Agregado en:**
	`@astrojs/preact@3.3.0`
	
	

Puedes habilitar las [devtools de Preact](https://preactjs.github.io/preact-devtools/) en desarrollo pasando un objeto con `` devtools: true `` a la configuración de tu integración `preact()`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';
export default defineConfig({  // ...  integrations: [preact({ devtools: true })],});
```

## Opciones <a id="opciones"></a>
[Sección titulada «Opciones»](#opciones)

### Combinando múltiples frameworks JSX <a id="combinando-múltiples-frameworks-jsx"></a>
[Sección titulada «Combinando múltiples frameworks JSX»](#combinando-múltiples-frameworks-jsx)

Cuando utilizas múltiples frameworks JSX (React, Preact, Solid) en el mismo proyecto, Astro necesita determinar qué transformaciones específicas de cada framework JSX deben usarse para cada uno de tus componentes. Si solo has añadido la integración de un framework JSX a tu proyecto, no se necesita configuración adicional.
Usa las opciones de configuración `include` (requerido) y `exclude` (opcional) para especificar qué archivos pertenecen a qué framework. Proporciona un array de archivos y/o carpetas en `include` para cada framework que estés utilizando. Se pueden usar comodines para incluir múltiples rutas de archivos.
Recomendamos colocar los componentes de un mismo framework en la misma carpeta (p. ej. `/components/react/` y `/components/solid/`) para que sea más fácil especificar tus inclusiones, pero esto no es obligatorio:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';import react from '@astrojs/react';import svelte from '@astrojs/svelte';import vue from '@astrojs/vue';import solid from '@astrojs/solid-js';
export default defineConfig({  // Habilita varios frameworks para soportar todo tipo de componentes.  // ¡No se necesita `include` si solo estás usando un único framework JSX!  integrations: [    preact({      include: ['**/preact/*'],    }),    react({      include: ['**/react/*'],    }),    solid({      include: ['**/solid/*'],    }),  ],});
```

## Ejemplos <a id="ejemplos"></a>
[Sección titulada «Ejemplos»](#ejemplos)

- El [ejemplo de Astro Preact](https://github.com/withastro/astro/tree/latest/examples/framework-preact) muestra cómo usar un componente interactivo de Preact en un proyecto de Astro.
- El [ejemplo de Astro Nanostores](https://github.com/withastro/astro/tree/latest/examples/with-nanostores) muestra cómo compartir el estado entre diferentes componentes — ¡e incluso entre diferentes frameworks! — en un proyecto de Astro.

## Más integraciones

### Frameworks UI

- 
- 
	
			![](/logos/alpine-js.svg)

### [
				@astrojs/alpinejs
			](/es/guides/integrations-guide/alpinejs/)
- 
- 
		
	
			![](/logos/preact.svg)

### [
				@astrojs/preact
			](/es/guides/integrations-guide/preact/)
- 
- 
		
	
			![](/logos/react.svg)

### [
				@astrojs/react
			](/es/guides/integrations-guide/react/)
- 
- 
		
	
			![](/logos/solid.svg)

### [
				@astrojs/solid⁠-⁠js
			](/es/guides/integrations-guide/solid-js/)
- 
- 
		
	
			![](/logos/svelte.svg)

### [
				@astrojs/svelte
			](/es/guides/integrations-guide/svelte/)
- 
- 
		
	
			![](/logos/vue.svg)

### [
				@astrojs/vue
			](/es/guides/integrations-guide/vue/)

### Adaptadores SSR

- 
- 
	
			![](/logos/cloudflare-pages.svg)

### [
				@astrojs/cloudflare
			](/es/guides/integrations-guide/cloudflare/)
- 
- 
		
	
			![](/logos/netlify.svg)

### [
				@astrojs/netlify
			](/es/guides/integrations-guide/netlify/)
- 
- 
		
	
			![](/logos/node.svg)

### [
				@astrojs/node
			](/es/guides/integrations-guide/node/)
- 
- 
		
	
			![](/logos/vercel.svg)

### [
				@astrojs/vercel
			](/es/guides/integrations-guide/vercel/)

### Otras integraciones

- 
- 
	
			![](/logos/markdoc.svg)

### [
				@astrojs/markdoc
			](/es/guides/integrations-guide/markdoc/)
- 
- 
		
	
			![](/logos/mdx.svg)

### [
				@astrojs/mdx
			](/es/guides/integrations-guide/mdx/)
- 
- 
		
	
			![](/logos/partytown.svg)

### [
				@astrojs/partytown
			](/es/guides/integrations-guide/partytown/)
- 
- 
		
	
			![](/logos/sitemap.svg)

### [
				@astrojs/sitemap
			](/es/guides/integrations-guide/sitemap/)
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