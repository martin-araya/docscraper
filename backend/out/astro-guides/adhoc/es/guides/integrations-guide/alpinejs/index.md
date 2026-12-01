---
title: '@astrojs/alpinejs | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/alpinejs
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.589660Z'
content_hash: fc87d52bf2f3c5f329cc647c327048b9279db7fc3c535560327ee0f8ac89d2c9
breadcrumbs: []
parent: null
order: 109
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.589660+00:00'
---

# @astrojs/
					alpinejs <a id="_top"></a>
v1.0.0
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/alpinejs/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/alpinejs)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/alpinejs/CHANGELOG.md)

Esta **[integración de Astro](/es/guides/integrations/)** añade [Alpine.js](https://alpinejs.dev/) a tu proyecto para que puedas usar Alpine.js en cualquier lugar de tu página.
## Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

Astro incluye un comando `` astro add `` para automatizar la configuración de las integraciones oficiales. Si lo prefieres, puedes [instalar las integraciones manualmente](#instalaci%C3%B3n-manual) en su lugar.
Para instalar `@astrojs/alpinejs`, ejecuta lo siguiente desde el directorio de tu proyecto y sigue las instrucciones:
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
npx astro add alpinejs
```

*Ventana de terminal*

```sh
pnpm astro add alpinejs
```

*Ventana de terminal*

```sh
yarn astro add alpinejs
```

Si tienes algún problema, [no dudes en informarnos en GitHub](https://github.com/withastro/astro/issues) e intenta los pasos de instalación manual a continuación.
### Instalación manual <a id="instalación-manual"></a>
[Sección titulada «Instalación manual»](#instalación-manual)

Primero, instala el paquete `@astrojs/alpinejs`.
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
npm install @astrojs/alpinejs
```

*Ventana de terminal*

```sh
pnpm add @astrojs/alpinejs
```

*Ventana de terminal*

```sh
yarn add @astrojs/alpinejs
```

La mayoría de los gestores de paquetes también instalarán las dependencias de pares asociadas. Sin embargo, si ves una advertencia como `` Cannot find package 'alpinejs' `` (o similar) al iniciar Astro, tendrás que instalar Alpine.js manualmente:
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
npm install alpinejs @types/alpinejs
```

*Ventana de terminal*

```sh
pnpm add alpinejs @types/alpinejs
```

*Ventana de terminal*

```sh
yarn add alpinejs @types/alpinejs
```

Luego, aplica la integración a tu archivo `astro.config.*` usando la propiedad `integrations`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import alpinejs from '@astrojs/alpinejs';
export default defineConfig({  // ...  integrations: [alpinejs()],});
```

## Opciones de configuración <a id="opciones-de-configuración"></a>
[Sección titulada «Opciones de configuración»](#opciones-de-configuración)

### `entrypoint` <a id="entrypoint"></a>
[Sección titulada «entrypoint»](#entrypoint)

**Tipo:** `string`

	**Agregado en:**
	`@astrojs/alpinejs@0.4.0`
	
	

Puedes extender Alpine configurando la opción `entrypoint` con un especificador de importación relativo a la raíz (p. ej. `` entrypoint: "/src/entrypoint" ``).
La exportación por defecto de este archivo debe ser una función que acepte una instancia de Alpine antes de iniciarse. Esto permite el uso de directivas personalizadas, complementos y otras personalizaciones para casos de uso avanzados.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import alpinejs from '@astrojs/alpinejs';
export default defineConfig({  // ...  integrations: [alpinejs({ entrypoint: '/src/entrypoint' })],});
```

*src/entrypoint.ts*

```js
import type { Alpine } from 'alpinejs'import intersect from '@alpinejs/intersect'
export default (Alpine: Alpine) => {    Alpine.plugin(intersect)}
```

## Uso <a id="uso"></a>
[Sección titulada «Uso»](#uso)

Una vez instalada la integración, puedes usar las directivas y la sintaxis de [Alpine.js](https://alpinejs.dev/) dentro de cualquier componente de Astro. El script de Alpine.js se añade y habilita automáticamente en cada página de tu sitio web, por lo que no se necesitan directivas de cliente. Añade los scripts de los complementos en el `<head>` de la página.
El siguiente ejemplo añade el [complemento Collapse de Alpine](https://alpinejs.dev/plugins/collapse) para expandir y colapsar el texto de un párrafo:
*src/pages/index.astro*

```text
------<html>  <head>    <!-- ... -->    <script defer src="https://cdn.jsdelivr.net/npm/@alpinejs/collapse@3.x.x/dist/cdn.min.js"></script>  </head>  <body>    <!-- ... -->    <div x-data="{ expanded: false }">      <button @click="expanded = ! expanded">Alternar contenido</button>
      <p id="foo" x-show="expanded" x-collapse>        Lorem ipsum      </p>    </div>  </body></html>
```

## Intellisense para TypeScript <a id="intellisense-para-typescript"></a>
[Sección titulada «Intellisense para TypeScript»](#intellisense-para-typescript)

La integración `@astrojs/alpine` añade `Alpine` al [objeto global window](/es/guides/typescript/#window-y-globalthis). Para el autocompletado del IDE, añade lo siguiente a tu `src/env.d.ts`:
*src/env.d.ts*

```ts
interface Window {  Alpine: import('alpinejs').Alpine;}
```

## Ejemplos <a id="ejemplos"></a>
[Sección titulada «Ejemplos»](#ejemplos)

- El [ejemplo de Astro y Alpine.js](https://github.com/withastro/astro/tree/main/examples/framework-alpine) muestra cómo usar Alpine.js en un proyecto de Astro.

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