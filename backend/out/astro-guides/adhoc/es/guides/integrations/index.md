---
title: Trabajando con integraciones | Docs
source_url: https://docs.astro.build/es/guides/integrations
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.847615Z'
content_hash: 7c059b80430b2ae25f32ce0fbfcd663178a976bc4b5b8a643b1672df7355e32f
breadcrumbs: []
parent: null
order: 128
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.847615+00:00'
---

# Trabajando con integraciones <a id="_top"></a>

Las **integraciones de Astro** añaden nuevas funcionalidades y comportamientos a tu proyecto con solo unas pocas líneas de código. Puedes usar una integración oficial, [integraciones creadas por la comunidad](#encontrar-m%C3%A1s-integraciones) o incluso [crear tu propia integración personalizada](#construir-tu-propia-integraci%C3%B3n).
Las integraciones pueden…
- Habilitar React, Vue, Svelte, Solid y otros frameworks populares de UI con un [renderizador](/es/guides/framework-components/).
- Habilitar el renderizado bajo demanda con un [adaptador](/es/guides/on-demand-rendering/).
- Integrar herramientas como MDX y Partytown con unas pocas líneas de código.
- Añadir nuevas funciones a tu proyecto, como la generación automática de sitemaps.
- Escribir código personalizado que se enganche al proceso de compilación, al servidor de desarrollo y más.

## Integraciones oficiales <a id="integraciones-oficiales"></a>
[Sección titulada «Integraciones oficiales»](#integraciones-oficiales)

Las siguientes integraciones son mantenidas por Astro.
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

## Configuración automática de integraciones <a id="configuración-automática-de-integraciones"></a>
[Sección titulada «Configuración automática de integraciones»](#configuración-automática-de-integraciones)

Astro incluye un comando `` astro add `` para automatizar la configuración de las integraciones oficiales. También se pueden añadir varios plugins de la comunidad usando este comando. Por favor, consulta la documentación propia de cada integración para comprobar si es compatible con `` astro add ``, o si debes [instalarla manualmente](#instalaci%C3%B3n-manual).
Ejecuta el comando `` astro add `` utilizando el gestor de paquetes de tu preferencia y nuestro asistente automático de integraciones actualizará tu archivo de configuración e instalará cualquier dependencia necesaria.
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
npx astro add react
```

*Ventana de terminal*

```shell
pnpm astro add react
```

*Ventana de terminal*

```shell
yarn astro add react
```

¡Incluso es posible añadir múltiples integraciones al mismo tiempo!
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

```shell
npx astro add react sitemap partytown
```

*Ventana de terminal*

```shell
pnpm astro add react sitemap partytown
```

*Ventana de terminal*

```shell
yarn astro add react sitemap partytown
```

### Instalación manual <a id="instalación-manual"></a>
[Sección titulada «Instalación manual»](#instalación-manual)

Las integraciones de Astro siempre se añaden a través de la propiedad `integrations` en tu archivo `astro.config.mjs`.
Hay tres formas comunes de importar una integración a tu proyecto de Astro:
1. [Instalar una integración desde un paquete npm](#instalar-un-paquete-npm).
2. Importar tu propia integración desde un archivo local dentro de tu proyecto.
3. Escribir tu integración en línea, directamente en tu archivo de configuración.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import installedIntegration from '@astrojs/vue';import localIntegration from './my-integration.js';
export default defineConfig({  integrations: [    // 1. Importado desde un paquete npm instalado    installedIntegration(),    // 2. Importado desde un archivo JS local    localIntegration(),    // 3. Un objeto en línea    { name: 'namespace:id', hooks: { /* ... */ } },  ]});
```

Consulta la referencia de la API de Integraciones para aprender todas las diferentes maneras en que puedes escribir una integración.
#### Instalar un paquete npm <a id="instalar-un-paquete-npm"></a>
[Sección titulada «Instalar un paquete npm»](#instalar-un-paquete-npm)

Instala una integración de un paquete npm utilizando un gestor de paquetes y luego actualiza `astro.config.mjs` manualmente.
Por ejemplo, para instalar la integración `@astrojs/sitemap`:
1. Instala la integración en las dependencias de tu proyecto utilizando tu gestor de paquetes preferido:




	
				
					
							[
								
								npm
							](#tab-panel-3-0)
						
							[
								
								pnpm
							](#tab-panel-3-1)
						
							[
								
								Yarn
							](#tab-panel-3-2)
						
				
			
	
	
	
		Ventana de terminal`` npm install @astrojs/sitemap ``
	

	
	
		Ventana de terminal`` pnpm add @astrojs/sitemap ``
	

	
	
		Ventana de terminal`` yarn add @astrojs/sitemap ``
2. Importa la integración en tu archivo `astro.config.mjs` y añádela a tu array `integrations[]`, junto con cualquier opción de configuración:

Ten en cuenta que diferentes integraciones pueden tener diferentes ajustes de configuración. Lee la documentación de cada integración y aplica cualquier opción de configuración necesaria a la integración que hayas elegido en `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import sitemap from '@astrojs/sitemap';
export default defineConfig({  // ...  integrations: [sitemap()],  // ...});
```

### Opciones personalizadas <a id="opciones-personalizadas"></a>
[Sección titulada «Opciones personalizadas»](#opciones-personalizadas)

Las integraciones casi siempre se crean como funciones factoría que devuelven el objeto de integración real. Esto te permite pasar argumentos y opciones a la función factoría para personalizar la integración según tu proyecto.
```js
integrations: [  // Ejemplo: Personaliza tu integración con argumentos de función    sitemap({ filter: (page) => !page.includes("/secret/") })]
```

### Alternar una integración <a id="alternar-una-integración"></a>
[Sección titulada «Alternar una integración»](#alternar-una-integración)

Las integraciones falsy se ignoran, por lo que puedes activar y desactivar integraciones sin preocuparte por dejar valores booleanos o `undefined` restantes.
```js
integrations: [  // Ejemplo: Omite la construcción de un sitemap en Windows  process.platform !== 'win32' && sitemap()]
```

## Actualizar integraciones <a id="actualizar-integraciones"></a>
[Sección titulada «Actualizar integraciones»](#actualizar-integraciones)

Para actualizar todas las integraciones oficiales a la vez, ejecuta el comando `@astrojs/upgrade`. Esto actualizará tanto Astro como todas las integraciones oficiales a sus últimas versiones.
### Actualización automática <a id="actualización-automática"></a>
[Sección titulada «Actualización automática»](#actualización-automática)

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

```shell
# Actualizar Astro y las integraciones oficiales a la vez a la última versiónnpx @astrojs/upgrade
```

*Ventana de terminal*

```shell
# Actualizar Astro y las integraciones oficiales a la vez a la última versiónpnpm dlx @astrojs/upgrade
```

*Ventana de terminal*

```shell
# Actualizar Astro y las integraciones oficiales a la vez a la última versiónyarn dlx @astrojs/upgrade
```

### Actualización manual <a id="actualización-manual"></a>
[Sección titulada «Actualización manual»](#actualización-manual)

Para actualizar una o más integraciones manualmente, usa el comando adecuado para tu gestor de paquetes.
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

```shell
# Ejemplo: actualizar las integraciones de React y Partytownnpm install @astrojs/react@latest @astrojs/partytown@latest
```

*Ventana de terminal*

```shell
# Ejemplo: actualizar las integraciones de React y Partytownpnpm add @astrojs/react@latest @astrojs/partytown@latest
```

*Ventana de terminal*

```shell
# Ejemplo: actualizar las integraciones de React y Partytownyarn add @astrojs/react@latest @astrojs/partytown@latest
```

## Eliminar una integración <a id="eliminar-una-integración"></a>
[Sección titulada «Eliminar una integración»](#eliminar-una-integración)

1. Para eliminar una integración, primero desinstala la integración de tu proyecto.




	
				
					
							[
								
								npm
							](#tab-panel-6-0)
						
							[
								
								pnpm
							](#tab-panel-6-1)
						
							[
								
								Yarn
							](#tab-panel-6-2)
						
				
			
	
	
	
		Ventana de terminal`` npm uninstall @astrojs/react ``
	

	
	
		Ventana de terminal`` pnpm remove @astrojs/react ``
	

	
	
		Ventana de terminal`` yarn remove @astrojs/react ``
2. A continuación, elimina la integración de tu archivo `astro.config.*`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import react from '@astrojs/react';
export default defineConfig({  integrations: [    react()  ]});
```

## Encontrar más integraciones <a id="encontrar-más-integraciones"></a>
[Sección titulada «Encontrar más integraciones»](#encontrar-más-integraciones)

Puedes encontrar muchas integraciones desarrolladas por la comunidad en el [Directorio de Integraciones de Astro](https://astro.build/integrations/). Sigue los enlaces para obtener instrucciones detalladas de uso y configuración.
## Construir tu propia integración <a id="construir-tu-propia-integración"></a>
[Sección titulada «Construir tu propia integración»](#construir-tu-propia-integración)

La API de integraciones de Astro está inspirada en Rollup y Vite, y diseñada para resultar familiar a cualquiera que haya escrito antes un plugin de Rollup o Vite.
Consulta la referencia de la API de Integraciones para aprender qué pueden hacer las integraciones y cómo escribir una tú mismo.
## Publicar tu integración en npm <a id="publicar-tu-integración-en-npm"></a>
[Sección titulada «Publicar tu integración en npm»](#publicar-tu-integración-en-npm)

Publicar un componente de Astro es una excelente manera de reutilizar tu trabajo existente en tus proyectos y de compartirlo con la comunidad de Astro en general. Los componentes de Astro se pueden publicar directamente e instalar desde npm, al igual que cualquier otro paquete de JavaScript.
¿Buscas inspiración? Revisa algunos de los [temas](https://astro.build/themes/) y [componentes](https://astro.build/integrations/) favoritos de la comunidad de Astro. También puedes [buscar en npm](https://www.npmjs.com/search?q=keywords:astro-component,withastro) para ver todo el catálogo público.
### Inicio rápido <a id="inicio-rápido"></a>
[Sección titulada «Inicio rápido»](#inicio-rápido)

Para empezar a desarrollar tu componente rápidamente, puedes usar una plantilla ya configurada.
- 
							[
								
								npm
							](#tab-panel-7-0)
						
- 
							[
								
								pnpm
							](#tab-panel-7-1)
						
- 
							[
								
								Yarn
							](#tab-panel-7-2)
						

*Ventana de terminal*

```shell
# Inicializa la plantilla de componentes de Astro en un nuevo directorionpm create astro@latest my-new-component-directory -- --template component
```

*Ventana de terminal*

```shell
# Inicializa la plantilla de componentes de Astro en un nuevo directoriopnpm create astro@latest my-new-component-directory -- --template component
```

*Ventana de terminal*

```shell
# Inicializa la plantilla de componentes de Astro en un nuevo directorioyarn create astro my-new-component-directory --template component
```

### Crear un paquete <a id="crear-un-paquete"></a>
[Sección titulada «Crear un paquete»](#crear-un-paquete)

Para crear un nuevo paquete, configura tu entorno de desarrollo para usar **workspaces** dentro de tu proyecto. Esto te permitirá desarrollar tu componente junto a una copia funcional de Astro.
- 

> **Directoriomy-new-component-directory/**

  - 

> **Directoriodemo/**

    - … para pruebas y demostración
  - package.json
  - 

> **Directoriopackages/**

    - 

> **Directoriomy-component/**

      - index.js
      - package.json
      - … archivos adicionales utilizados por el paquete

Este ejemplo, llamado `my-project`, crea un proyecto con un único paquete, llamado `my-component`, y un directorio `demo/` para probar y demostrar el componente.
Esto se configura en el archivo `package.json` de la raíz del proyecto:
```json
{  "name": "my-project",  "workspaces": ["demo", "packages/*"]}
```

En este ejemplo, se pueden desarrollar múltiples paquetes juntos desde el directorio `packages`. Estos paquetes también se pueden referenciar desde `demo`, donde puedes instalar una copia funcional de Astro.
- 
							[
								
								npm
							](#tab-panel-8-0)
						
- 
							[
								
								pnpm
							](#tab-panel-8-1)
						
- 
							[
								
								Yarn
							](#tab-panel-8-2)
						

*Ventana de terminal*

```shell
npm create astro@latest demo -- --template minimal
```

*Ventana de terminal*

```shell
pnpm create astro@latest demo -- --template minimal
```

*Ventana de terminal*

```shell
yarn create astro demo --template minimal
```

Hay dos archivos iniciales que conformarán tu paquete individual: `package.json` e `index.js`.
#### `package.json` <a id="packagejson"></a>
[Sección titulada «package.json»](#packagejson)

El `package.json` en el directorio del paquete incluye toda la información relacionada con tu paquete, incluyendo su descripción, dependencias y cualquier otro metadato del paquete.
```json
{  "name": "my-component",  "description": "Descripción del componente",  "version": "1.0.0",  "homepage": "https://github.com/owner/project#readme",  "type": "module",  "exports": {    ".": "./index.js",    "./astro": "./MyAstroComponent.astro",    "./react": "./MyReactComponent.jsx"  },  "files": ["index.js", "MyAstroComponent.astro", "MyReactComponent.jsx"],  "keywords": ["astro-component", "withastro", "... etc", "... etc"]}
```

##### `description` <a id="description"></a>
[Sección titulada «description»](#description)

Una breve descripción de tu componente utilizada para ayudar a otros a saber qué hace.
```json
{  "description": "Un generador de elementos de Astro"}
```

##### `type` <a id="type"></a>
[Sección titulada «type»](#type)

El formato de módulo utilizado por Node.js y Astro para interpretar tus archivos `index.js`.
```json
{  "type": "module"}
```

Usa `` "type": "module" `` para que tu `index.js` pueda usarse como punto de entrada con `import` y `export` .
##### `homepage` <a id="homepage"></a>
[Sección titulada «homepage»](#homepage)

La URL de la página principal del proyecto.
```json
{  "homepage": "https://github.com/owner/project#readme"}
```

Esta es una excelente manera de dirigir a los usuarios a una demostración en línea, documentación o a la página principal de tu proyecto.
##### `exports` <a id="exports"></a>
[Sección titulada «exports»](#exports)

Los puntos de entrada de un paquete cuando se importa por su nombre.
```json
{  "exports": {    ".": "./index.js",    "./astro": "./MyAstroComponent.astro",    "./react": "./MyReactComponent.jsx"  }}
```

En este ejemplo, importar `my-component` usaría `index.js`, mientras que importar `my-component/astro` o `my-component/react` usaría `MyAstroComponent.astro` o `MyReactComponent.jsx` respectivamente.
##### `files` <a id="files"></a>
[Sección titulada «files»](#files)

Una optimización opcional para excluir archivos innecesarios del paquete enviado a los usuarios a través de npm. Ten en cuenta que **solo los archivos listados aquí se incluirán en tu paquete**, por lo que si agregas o cambias archivos necesarios para que tu paquete funcione, debes actualizar esta lista en consecuencia.
```json
{  "files": ["index.js", "MyAstroComponent.astro", "MyReactComponent.jsx"]}
```

##### `keywords` <a id="keywords"></a>
[Sección titulada «keywords»](#keywords)

Un array de palabras clave relevantes para tu componente, utilizado para ayudar a otros a [encontrar tu componente en npm](https://www.npmjs.com/search?q=keywords:astro-component,withastro) y en cualquier otro catálogo de búsqueda.
Agrega `astro-component`, `astro-integration`, o `withastro` como una palabra clave especial para maximizar su visibilidad en el ecosistema de Astro.
```json
{  "keywords": ["astro-component", "withastro", "... etc", "... etc"]}
```

---

#### `index.js` <a id="indexjs"></a>
[Sección titulada «index.js»](#indexjs)

El **punto de entrada principal del paquete** utilizado siempre que se importa tu paquete.
```js
export { default as MyAstroComponent } from './MyAstroComponent.astro';export { default as MyReactComponent } from './MyReactComponent.jsx';
```

Esto te permite empaquetar múltiples componentes juntos en una única interfaz.
##### Ejemplo: Uso de importaciones con nombre <a id="ejemplo-uso-de-importaciones-con-nombre"></a>
[Sección titulada «Ejemplo: Uso de importaciones con nombre»](#ejemplo-uso-de-importaciones-con-nombre)

```text
---import { MyAstroComponent } from 'my-component';import { MyReactComponent } from 'my-component';---<MyAstroComponent /><MyReactComponent />
```

##### Ejemplo: Uso de importaciones de espacio de nombres <a id="ejemplo-uso-de-importaciones-de-espacio-de-nombres"></a>
[Sección titulada «Ejemplo: Uso de importaciones de espacio de nombres»](#ejemplo-uso-de-importaciones-de-espacio-de-nombres)

```text
---import * as Example from 'my-component';---<Example.MyAstroComponent /><Example.MyReactComponent />
```

##### Ejemplo: Uso de importaciones individuales <a id="ejemplo-uso-de-importaciones-individuales"></a>
[Sección titulada «Ejemplo: Uso de importaciones individuales»](#ejemplo-uso-de-importaciones-individuales)

```text
---import MyAstroComponent from 'my-component/astro';import MyReactComponent from 'my-component/react';---<MyAstroComponent /><MyReactComponent />
```

---

### Desarrollo de tu paquete <a id="desarrollo-de-tu-paquete"></a>
[Sección titulada «Desarrollo de tu paquete»](#desarrollo-de-tu-paquete)

Astro no tiene un “modo de paquete” dedicado para el desarrollo. En su lugar, debes usar un proyecto de demostración para desarrollar y probar tu paquete dentro de tu proyecto. Este puede ser un sitio web privado utilizado únicamente para desarrollo, o un sitio web público de demostración/documentación para tu paquete.
Si estás extrayendo componentes de un proyecto existente, incluso puedes continuar usando ese proyecto para desarrollar tus componentes recién extraídos.
### Probar tu componente <a id="probar-tu-componente"></a>
[Sección titulada «Probar tu componente»](#probar-tu-componente)

Actualmente, Astro no incluye un ejecutor de pruebas. *(Si te interesa ayudar con esto, [¡únete a nosotros en Discord!](https://astro.build/chat))*
Puedes [probar componentes de Astro con la Container API](/es/guides/testing/#vitest-y-la-container-api). También puedes crear páginas de prueba en tu proyecto de demostración:
1. Agrega un directorio `__fixtures__` a tu directorio `demo/src/pages`.
2. Agrega una nueva página por cada prueba que te gustaría ejecutar.
3. Cada página debe incluir un uso diferente del componente que te gustaría probar.
4. Ejecuta `` astro build `` para compilar tus fixtures y luego compara la salida del directorio `dist/__fixtures__/` con lo que esperabas.
Directoriomy-project/demo/src/pages/\_\_fixtures\_\_/
test-name-01.astrotest-name-02.astrotest-name-03.astro

### Publicar tu componente <a id="publicar-tu-componente"></a>
[Sección titulada «Publicar tu componente»](#publicar-tu-componente)

Una vez que tengas tu paquete listo, puedes publicarlo en npm usando el comando `` npm publish ``. Si esto falla, asegúrate de haber iniciado sesión con `` npm login `` y de que tu archivo `package.json` esté correcto. Si se ejecuta con éxito, ¡ya terminaste!
Ten en cuenta que no hubo un paso de `compilación` para los paquetes de Astro. Cualquier tipo de archivo que Astro admita de forma nativa, como `.astro`, `.ts`, `.jsx`, y `.css`, se puede publicar directamente sin un paso de compilación.
Si necesitas utilizar otro tipo de archivo que Astro no admita de forma nativa, añade un paso de compilación a tu paquete. Este ejercicio avanzado corre por tu cuenta.
### Biblioteca de integraciones <a id="biblioteca-de-integraciones"></a>
[Sección titulada «Biblioteca de integraciones»](#biblioteca-de-integraciones)

¡Comparte tu gran trabajo añadiendo tu integración a nuestra [biblioteca de integraciones](https://astro.build/integrations/)!
#### Datos de `package.json` <a id="datos-de-packagejson"></a>
[Sección titulada «Datos de package.json»](#datos-de-packagejson)

La biblioteca se actualiza automáticamente cada semana, incorporando todos los paquetes publicados en npm con la palabra clave `astro-component`, `astro-integration`, o `withastro`.
La biblioteca de integraciones lee los datos de `name`, `description`, `repository` y `homepage` desde tu archivo `package.json`.
¡Los avatares son una excelente manera de destacar tu marca en la biblioteca! Una vez que tu paquete esté publicado, puedes [abrir una incidencia en GitHub](https://github.com/withastro/astro.build/issues/new/choose) con tu avatar adjunto y lo agregaremos a tu listado.
#### Categorías <a id="categorías"></a>
[Sección titulada «Categorías»](#categorías)

Además de la palabra clave obligatoria `astro-component`, `astro-integration` o `withastro`, también se utilizan palabras clave especiales para organizar los paquetes de forma automática. Incluir cualquiera de las siguientes palabras clave añadirá tu integración a la categoría correspondiente en nuestra biblioteca de integraciones.
```mermaid
block-beta
columns 2
  h_0["<b>categoría</b>"]
  h_1["<b>palabras clave</b>"]
  c_0_0["Accesibilidad"]
  c_0_1["`a11y`, `accessibility`"]
  c_1_0["Adaptadores"]
  c_1_1["`astro-adapter`"]
  c_2_0["Analíticas"]
  c_2_1["`analytics`"]
  c_3_0["CSS + UI"]
  c_3_1["`css`, `ui`, `icon`, `icons`, `renderer`"]
  c_4_0["Frameworks"]
  c_4_1["`renderer`"]
  c_5_0["Cargadores de contenido"]
  c_5_1["`astro-loader`"]
  c_6_0["Imágenes + Multimedia"]
  c_6_1["`media`, `image`, `images`, `video`, `audio`"]
  c_7_0["Rendimiento + SEO"]
  c_7_1["`performance`, `perf`, `seo`, `optimization`"]
  c_8_0["Barra de herramientas de desarrollo"]
  c_8_1["`devtools`, `dev-overlay`, `dev-toolbar`"]
  c_9_0["Utilidades"]
  c_9_1["`tooling`, `utils`, `utility`"]
```

| categoría | palabras clave |
|---|---|
| Accesibilidad | `a11y`, `accessibility` |
| Adaptadores | `astro-adapter` |
| Analíticas | `analytics` |
| CSS + UI | `css`, `ui`, `icon`, `icons`, `renderer` |
| Frameworks | `renderer` |
| Cargadores de contenido | `astro-loader` |
| Imágenes + Multimedia | `media`, `image`, `images`, `video`, `audio` |
| Rendimiento + SEO | `performance`, `perf`, `seo`, `optimization` |
| Barra de herramientas de desarrollo | `devtools`, `dev-overlay`, `dev-toolbar` |
| Utilidades | `tooling`, `utils`, `utility` |


Los paquetes que no incluyan ninguna palabra clave que coincida con una categoría se mostrarán como `Uncategorized`.
### Compartir <a id="compartir"></a>
[Sección titulada «Compartir»](#compartir)

Te animamos a compartir tu trabajo, de verdad nos encanta ver lo que crean nuestros talentosos Astronautas. ¡Ven a compartir lo que has creado con nosotros en nuestro [Discord](https://astro.build/chat) o menciona a [@astrodotbuild](https://twitter.com/astrodotbuild) en un Tweet!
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