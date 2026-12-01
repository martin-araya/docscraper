---
title: '@astrojs/react | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/react
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.751775Z'
content_hash: b579a07865da4f8cbbceb33ced65bfa6f277a92db04418b0dd592270b56bfbde
breadcrumbs: []
parent: null
order: 121
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.751775+00:00'
---

# @astrojs/
					react <a id="_top"></a>
v7.1.9
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/react/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/react)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/react/CHANGELOG.md)

Esta **[integración de Astro](/es/guides/integrations/)** habilita el renderizado y la hidratación del lado del cliente para tus componentes de [React](https://es.react.dev/).
## Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

Astro incluye un comando `` astro add `` para automatizar la configuración de las integraciones oficiales. Si lo prefieres, puedes [instalar las integraciones manualmente](#instalaci%C3%B3n-manual) en su lugar.
Para instalar `@astrojs/react`, ejecuta lo siguiente desde el directorio de tu proyecto y sigue las instrucciones:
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
npx astro add react
```

*Ventana de terminal*

```sh
pnpm astro add react
```

*Ventana de terminal*

```sh
yarn astro add react
```

Si encuentras algún problema, [no dudes en reportarlo en GitHub](https://github.com/withastro/astro/issues) y prueba los pasos de instalación manual a continuación.
### Instalación manual <a id="instalación-manual"></a>
[Sección titulada «Instalación manual»](#instalación-manual)

Primero, instala el paquete `@astrojs/react`:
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
npm install @astrojs/react
```

*Ventana de terminal*

```sh
pnpm add @astrojs/react
```

*Ventana de terminal*

```sh
yarn add @astrojs/react
```

La mayoría de los gestores de paquetes también instalarán las dependencias de pares asociadas. Si ves una advertencia como `` Cannot find package 'react' `` (o similar) al iniciar Astro, necesitarás instalar `react` y `react-dom` con sus definiciones de tipos:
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
npm install react react-dom @types/react @types/react-dom
```

*Ventana de terminal*

```sh
pnpm add react react-dom @types/react @types/react-dom
```

*Ventana de terminal*

```sh
yarn add react react-dom @types/react @types/react-dom
```

Luego, aplica la integración en tu archivo `astro.config.*` usando la propiedad `integrations`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  // ...  integrations: [react()],});
```

Y agrega el siguiente código al archivo `tsconfig.json`.
*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"],  "compilerOptions": {    "jsx": "react-jsx",    "jsxImportSource": "react"  }}
```

## Primeros pasos <a id="primeros-pasos"></a>
[Sección titulada «Primeros pasos»](#primeros-pasos)

Para usar tu primer componente de React en Astro, dirígete a nuestra [documentación de frameworks de UI](/es/guides/framework-components/#uso-de-componentes-de-frameworks). Explorarás:
- 📦 cómo se cargan los componentes del framework,
- 💧 opciones de hidratación del lado del cliente y
- 🤝 oportunidades para mezclar y anidar frameworks

## Integrar Acciones con `useActionState()` <a id="integrar-acciones-con-useactionstate"></a>
[Sección titulada «Integrar Acciones con useActionState()»](#integrar-acciones-con-useactionstate)

La integración de `@astrojs/react` proporciona dos funciones para usar con las [Acciones de Astro](/es/guides/actions/): `withState()` y `getActionState()`.
Estas se utilizan con el [hook useActionState() de React](https://es.react.dev/reference/react/useActionState) para leer y actualizar el estado del lado del cliente al ejecutar acciones durante el envío de formularios.
### `withState()` <a id="withstate"></a>
[Sección titulada «withState()»](#withstate)

**Tipo:** `` (action: FormFn<T>) => (state: T, formData: FormData) => FormFn<T> ``

	**Agregado en:**
	`@astrojs/react@4.4.0`
	
	

Puedes pasar `withState()` y la acción que deseas ejecutar al hook `useActionState()` de React como la función de acción del formulario. El siguiente ejemplo pasa una acción `like` para incrementar un contador, junto con un estado inicial de `0` likes.
*Like.tsx*

```jsx
import { actions } from 'astro:actions';import { withState } from '@astrojs/react/actions';import { useActionState } from "react";
export function Like({ postId }: { postId: string }) {  const [state, action, pending] = useActionState(    withState(actions.like),    { data: 0, error: undefined }, // likes y errores iniciales  );
  return (    <form action={action}>      <input type="hidden" name="postId" value={postId} />      <button disabled={pending}>{state.data} ❤️</button>    </form>  );}
```

La función `withState()` hará coincidir los tipos de la acción con las expectativas de React y conservará los metadatos utilizados para la mejora progresiva, permitiendo que funcione incluso cuando JavaScript esté deshabilitado en el dispositivo del usuario.
### `getActionState()` <a id="getactionstate"></a>
[Sección titulada «getActionState()»](#getactionstate)

**Tipo:** `` (context: ActionAPIContext) => Promise<T> ``

	**Agregado en:**
	`@astrojs/react@4.4.0`
	
	

Puedes acceder al estado almacenado por `useActionState()` en el servidor dentro del `handler` de tu acción con `getActionState()`. Este acepta [contexto de la API de Astro (EN)](/es/reference/api-reference/#the-context-object), y opcionalmente, puedes aplicar un tipo al resultado.
El siguiente ejemplo obtiene el valor actual de likes de un contador, tipado como número, para crear una acción `like` de incremento:
*actions.ts*

```ts
import { defineAction, type SafeResult } from 'astro:actions';import { z } from 'astro/zod';import { getActionState } from '@astrojs/react/actions';
export const server = {  like: defineAction({    input: z.object({      postId: z.string(),    }),    handler: async ({ postId }, ctx) => {      const { data: currentLikes = 0, error } = await getActionState<SafeResult<any, number>>(ctx);
      // manejar errores      if (error) throw error;
      // escribir en la base de datos      return currentLikes + 1;    },  })};
```

## Opciones <a id="opciones"></a>
[Sección titulada «Opciones»](#opciones)

### Combinar múltiples frameworks JSX <a id="combinar-múltiples-frameworks-jsx"></a>
[Sección titulada «Combinar múltiples frameworks JSX»](#combinar-múltiples-frameworks-jsx)

Cuando utilizas múltiples frameworks JSX (React, Preact, Solid) en el mismo proyecto, Astro necesita determinar qué transformaciones específicas de cada framework JSX deben usarse para cada uno de tus componentes. Si solo has añadido una integración de framework JSX a tu proyecto, no es necesaria ninguna configuración adicional.
Utiliza las opciones de configuración `include` (requerido) y `exclude` (opcional) para especificar qué archivos pertenecen a qué framework. Proporciona un arreglo de archivos y/o carpetas en `include` para cada framework que estés utilizando. Se pueden usar comodines para incluir múltiples rutas de archivos.
Recomendamos colocar los componentes de cada framework en la misma carpeta (p. ej. `/components/react/` y `/components/solid/`) para facilitar la especificación de tus inclusiones, pero esto no es obligatorio:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';import react from '@astrojs/react';import svelte from '@astrojs/svelte';import vue from '@astrojs/vue';import solid from '@astrojs/solid-js';
export default defineConfig({  // Habilita múltiples frameworks para soportar todo tipo de componentes.  // ¡No se necesita `include` si solo estás utilizando un único framework JSX!  integrations: [    preact({      include: ['**/preact/*'],    }),    react({      include: ['**/react/*'],    }),    solid({      include: ['**/solid/*'],    }),  ],});
```

### React Compiler <a id="react-compiler"></a>
[Sección titulada «React Compiler»](#react-compiler)

**Tipo:** `` boolean | object ``  

**Predeterminado:** `false`

	**Agregado en:**
	`@astrojs/react@7.0.0`
	
	

Por defecto, `@astrojs/react` usa [Oxc](https://oxc.rs/) para compilar tu JSX y habilitar Fast Refresh. No memoiza tus componentes ni hooks.
Establece `` compiler: true `` para memoizar automáticamente los componentes y hooks del cliente con el [compilador experimental de React de Oxc](https://oxc.rs/docs/guide/usage/transformer/react-compiler). Esto puede reducir los renderizados innecesarios sin tener que escribir `useMemo()`, `useCallback()`, o `React.memo()` tú mismo.
El compilador requiere la instalación de [`oxc-transform-react`](https://www.npmjs.com/package/oxc-transform-react):
- 
							[
								
								npm
							](#tab-panel-3-0)
						
- 
							[
								
								pnpm
							](#tab-panel-3-1)
						
- 
							[
								
								Yarn
							](#tab-panel-3-2)
						

*Ventana de terminal*

```sh
npm install -D oxc-transform-react
```

*Ventana de terminal*

```sh
pnpm add -D oxc-transform-react
```

*Ventana de terminal*

```sh
yarn add -D oxc-transform-react
```

El compilador apunta a la versión de React que tengas instalada. React 17 y 18 no incluyen los helpers de tiempo de ejecución del compilador. Si tu proyecto usa una de estas versiones, también instala [`react-compiler-runtime`](https://www.npmjs.com/package/react-compiler-runtime):
- 
							[
								
								npm
							](#tab-panel-4-0)
						
- 
							[
								
								pnpm
							](#tab-panel-4-1)
						
- 
							[
								
								Yarn
							](#tab-panel-4-2)
						

*Ventana de terminal*

```sh
npm install react-compiler-runtime
```

*Ventana de terminal*

```sh
pnpm add react-compiler-runtime
```

*Ventana de terminal*

```sh
yarn add react-compiler-runtime
```

Luego, habilita el compilador en tu integración de React:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  integrations: [    react({ compiler: true }),  ],});
```

También puedes pasar un objeto para tener un control más preciso sobre la configuración del compilador.
El siguiente ejemplo configura `compilationMode` para compilar solo los componentes y hooks marcados con una directiva `` "use memo" ``:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  integrations: [    react({      compiler: {        compilationMode: 'annotation',      },    }),  ],});
```

El compilador se aplica en cualquier lugar donde apliquen las [opciones `include` y `exclude`](#combinar-m%C3%BAltiples-frameworks-jsx) de la integración. Omite el renderizado en el servidor, las dependencias y los archivos `.astro`.
### Parseo de children <a id="parseo-de-children"></a>
[Sección titulada «Parseo de children»](#parseo-de-children)

Los children pasados a un componente de React desde un componente de Astro se parsean como cadenas de texto plano, no como nodos de React.
Por ejemplo, el `` <ReactComponent /> `` a continuación solo recibirá un único elemento hijo:
```text
---import ReactComponent from './ReactComponent';---
<ReactComponent>  <div>uno</div>  <div>dos</div></ReactComponent>
```

Si estás utilizando una biblioteca que espera recibir más de un elemento hijo, por ejemplo, para poder ubicar ciertos elementos en diferentes lugares, es posible que esto represente un obstáculo.
Puedes configurar el flag experimental `experimentalReactChildren` para indicarle a Astro que siempre pase los children a React como nodos del DOM virtual de React. Esto tiene cierto costo en tiempo de ejecución, pero puede ayudar con la compatibilidad.
Puedes habilitar esta opción en la configuración de la integración de React:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  // ...  integrations: [    react({      experimentalReactChildren: true,    }),  ],});
```

### Deshabilitar streaming (experimental) <a id="deshabilitar-streaming-experimental"></a>
[Sección titulada «Deshabilitar streaming (experimental)»](#deshabilitar-streaming-experimental)

Astro hace streaming de la salida de los componentes de React por defecto. Sin embargo, puedes deshabilitar este comportamiento activando la opción `experimentalDisableStreaming`. Esto es particularmente útil para soportar bibliotecas que no funcionan bien con el streaming, como algunas soluciones CSS-in-JS.
Para deshabilitar el streaming en todos los componentes de React en tu proyecto, configura `@astrojs/react` con `` experimentalDisableStreaming: true ``:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  // ...  integrations: [    react({      experimentalDisableStreaming: true,    })  ]});
```

## Actualizar la integración de React a v7.0.0 <a id="actualizar-la-integración-de-react-a-v700"></a>
[Sección titulada «Actualizar la integración de React a v7.0.0»](#actualizar-la-integración-de-react-a-v700)

`@astrojs/react` v7.0.0 reemplaza Babel con [Oxc](https://oxc.rs/) para compilar JSX, habilitar Fast Refresh y se actualiza a `@vitejs/plugin-react` v6.
### Eliminada: opción `babel` <a id="eliminada-opción-babel"></a>
[Sección titulada «Eliminada: opción babel»](#eliminada-opción-babel)

Configura transformaciones personalizadas de Babel con [`@rolldown/plugin-babel`](https://github.com/rolldown/plugins/tree/main/packages/babel) en [`vite.plugins` (EN)](/es/reference/configuration-reference/#vite) en lugar de la opción `babel` eliminada.
Instala `@rolldown/plugin-babel` y `@babel/core`:
- 
							[
								
								npm
							](#tab-panel-5-0)
						
- 
							[
								
								pnpm
							](#tab-panel-5-1)
						
- 
							[
								
								Yarn
							](#tab-panel-5-2)
						

*Ventana de terminal*

```sh
npm install -D @rolldown/plugin-babel @babel/core
```

*Ventana de terminal*

```sh
pnpm add -D @rolldown/plugin-babel @babel/core
```

*Ventana de terminal*

```sh
yarn add -D @rolldown/plugin-babel @babel/core
```

Luego, mueve tus plugins y presets de Babel a un plugin `babel()` en `vite.plugins`.
El siguiente ejemplo mueve `babel-plugin-styled-components` fuera de la opción `babel` eliminada:
*astro.config.mjs*

```js
import react from '@astrojs/react';import babel from '@rolldown/plugin-babel';import { defineConfig } from 'astro/config';
export default defineConfig({  integrations: [    react({      babel: {        plugins: ['babel-plugin-styled-components'],      },    }),    react(),  ],  vite: {    plugins: [      babel({        plugins: ['babel-plugin-styled-components'],      }),    ],  },});
```

Para las transformaciones condicionales configuradas previamente con un callback de `babel`, consulta los [`overrides` y hooks de presets de `@rolldown/plugin-babel`](https://github.com/rolldown/plugins/tree/main/packages/babel#options).
Puedes combinar `babel()` con [`` compiler: true ``](#react-compiler). Si tu configuración de Babel incluye `babel-plugin-react-compiler`, elimínalo primero. Esto evita aplicar las transformaciones del React Compiler dos veces a los mismos componentes.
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