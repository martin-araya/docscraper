---
title: TypeScript | Docs
source_url: https://docs.astro.build/es/guides/typescript
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.133474Z'
content_hash: a2c09be1cc0dace4df019ed85d2ba2c1182e6fc0cc5037e21c296fb28ce83bd6
breadcrumbs: []
parent: null
order: 160
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.133474+00:00'
---

# TypeScript <a id="_top"></a>

Astro incluye compatibilidad integrada con [TypeScript](https://www.typescriptlang.org/). Puedes importar archivos `.ts` y `.tsx` en tu proyecto Astro, escribir código en TypeScript directamente dentro de tu [componente Astro](/es/basics/astro-components/#script-de-un-componente) e incluso usar un archivo [`astro.config.ts`](/es/guides/configuring-astro/#el-archivo-de-configuraci%C3%B3n-de-astro) para la configuración de Astro si lo prefieres.
Al usar TypeScript, puedes evitar errores en tiempo de ejecución definiendo los tipos de los objetos y componentes en tu código. Por ejemplo, si usas TypeScript para [especificar los tipos de las propiedades de tu componente](#propiedades-de-componente), aparecerá un error en tu editor si asignas un prop que tu componente no admite.
No necesitas escribir código en TypeScript en tus proyectos Astro para beneficiarte de sus ventajas. Astro siempre trata el código de tus componentes como si fuera TypeScript, y la  deducirá todo lo que pueda para ofrecerte autocompletado, sugerencias y avisos de errores en tu editor.
El servidor de desarrollo de Astro no realiza ningún tipo de comprobación de tipos, pero puedes usar un [script independiente](#verificaci%C3%B3n-de-tipos) para detectar errores de tipos desde la línea de comandos.
## Configuración <a id="configuración"></a>
[Sección titulada «Configuración»](#configuración)

Los proyectos iniciales de Astro incluyen un archivo `tsconfig.json` en tu proyecto. Aunque no escribas código en TypeScript, este archivo es importante para que herramientas como Astro y VS Code sepan cómo interpretar tu proyecto. Algunas funciones (como la importación de paquetes de npm) no son totalmente compatibles con el editor si no se dispone de un archivo `tsconfig.json`. Si instalas Astro manualmente, asegúrate de crear este archivo tú mismo.
### Plantillas de TSConfig <a id="plantillas-de-tsconfig"></a>
[Sección titulada «Plantillas de TSConfig»](#plantillas-de-tsconfig)

Astro incluye tres plantillas extensibles de `tsconfig.json`: `base`, `strict` y `strictest`. La plantilla `base` permite el uso de las características modernas de JavaScript y también se usa como base para las demás plantillas. Recomendamos usar `strict` o `strictest` si tienes pensado escribir en TypeScript en tu proyecto. Puedes consultar y comparar las configuraciones de las tres plantillas en [astro/tsconfigs/](https://github.com/withastro/astro/blob/main/packages/astro/tsconfigs/).
Para heredar de una de las plantillas, usa [la opción `extends`](https://www.typescriptlang.org/tsconfig#extends):
*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/base"}
```

Además, recomendamos configurar `include` y `exclude` de la siguiente manera para aprovechar los tipos de Astro y evitar la revisión de los archivos compilados:
*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/base",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

### Plugin de TypeScript para editores <a id="plugin-de-typescript-para-editores"></a>

El [plugin de Astro para TypeScript](https://www.npmjs.com/package/@astrojs/ts-plugin) se puede instalar por separado si no usas la [extensión oficial de Astro para VS Code](https://marketplace.visualstudio.com/items?itemName=astro-build.astro-vscode). La extensión de VS Code instala y configura automáticamente este plugin, por lo que no es necesario instalar ambos.
Este plugin solo funciona en el editor. Al ejecutar `tsc` en la terminal, los archivos `.astro` se ignoran por completo. En su lugar, puedes usar [el comando de la CLI `` astro check ``](/es/reference/cli-reference/#astro-check) para comprobar tanto los archivos `.astro` como los `.ts`.
Este plugin también soporta la importación de archivos `.astro` a partir de archivos `.ts` (lo cual puede resultar útil para volver a exportarlos).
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
npm install @astrojs/ts-plugin
```

*Ventana de terminal*

```shell
pnpm add @astrojs/ts-plugin
```

*Ventana de terminal*

```shell
yarn add @astrojs/ts-plugin
```

A continuación, añade lo siguiente a tu archivo `tsconfig.json`:
*tsconfig.json*

```json
{  "compilerOptions": {    "plugins": [      {        "name": "@astrojs/ts-plugin"      },    ],  }}
```

Para comprobar que el plugin funciona, crea un archivo `.ts` e importa un componente Astro en él. No deberías recibir ningún mensaje de advertencia del editor.
### Frameworks de UI <a id="frameworks-de-ui"></a>
[Sección titulada «Frameworks de UI»](#frameworks-de-ui)

Si tu proyecto usa una [framework de UI](/es/guides/framework-components/), es posible que se necesiten ajustes adicionales en función del framework. Consulta la documentación de TypeScript de tu framework para obtener más información. ([Vue](https://vuejs.org/guide/typescript/overview.html#using-vue-with-typescript), [React](https://react-typescript-cheatsheet.netlify.app/docs/basic/setup), [Preact](https://preactjs.com/guide/v10/typescript), [Solid](https://docs.solidjs.com/configuration/typescript), [Svelte](https://svelte.dev/docs/svelte/typescript))
## Importaciones de tipos <a id="importaciones-de-tipos"></a>
[Sección titulada «Importaciones de tipos»](#importaciones-de-tipos)

Usa importaciones de tipos explícitas y exportaciones siempre que sea posible.
```js
import { SomeType } from './script';import type { SomeType } from './script';
```

De esta forma, evitas casos extremos en los que el empaquetador de Astro podría intentar empaquetar erróneamente los tipos que has importado como si fueran JavaScript.
Puedes configurar TypeScript para que exija el uso de importaciones de tipos en tu archivo `tsconfig.json`. Configura [`verbatimModuleSyntax`](https://www.typescriptlang.org/tsconfig#verbatimModuleSyntax) en `true`. TypeScript comprobará tus importaciones y te indicará cuándo debes usar `` import type ``. Esta configuración está activada por defecto en todos nuestros ajustes preestablecidos.
*tsconfig.json*

```json
{  "compilerOptions": {    "verbatimModuleSyntax": true  }}
```

## Alias de importación <a id="alias-de-importación"></a>
[Sección titulada «Alias de importación»](#alias-de-importación)

Astro soporta alias de importación que puedes definir en la configuración `paths` de tu archivo `tsconfig.json`. [Consulta nuestra guía de importaciones](/es/guides/imports/#alias) para aprender más.
*src/pages/about/nate.astro*

```text
---import HolaMundo from '@components/HolaMundo.astro';import Layout from '@layouts/Layout.astro';---
```

*tsconfig.json*

```json
{  "compilerOptions": {    "paths": {      "@components/*": ["./src/components/*"],      "@layouts/*": ["./src/layouts/*"]    }  }}
```

## Extender tipos globales <a id="extender-tipos-globales"></a>
[Sección titulada «Extender tipos globales»](#extender-tipos-globales)

Puedes crear el archivo `src/env.d.ts` como convención para añadir declaraciones de tipos personalizados, o para aprovechar los tipos de Astro si no dispones de un archivo `tsconfig.json`:
*src/env.d.ts*

```ts
// Declaraciones de tipos personalizadosdeclare var myString: string;
// Tipos de Astro, no son necesarios si ya tienes un archivo `tsconfig.json`./// <reference path="../.astro/types.d.ts" />
```

### `window` y `globalThis` <a id="window-y-globalthis"></a>
[Sección titulada «window y globalThis»](#window-y-globalthis)

Es posible que quieras agregar una propiedad al objeto global. Para ello, puedes añadir declaraciones de nivel superior usando la palabra clave `declare` en tu archivo `env.d.ts`:
*src/env.d.ts*

```ts
declare var myString: string;declare function myFunction(): boolean;
```

Esto proporcionará un tipo a `globalThis.myString` y `globalThis.myFunction`, así como a `window.myString` y `window.myFunction`.
Ten en cuenta que `window` solo está disponible en el código del lado del cliente. `globalThis` está disponible tanto en el lado del servidor como en el lado del cliente, pero su valor en el lado del servidor no se compartirá con el cliente.
Si solo quieres definir una propiedad en el objeto `window`, proporciona una interfaz `Window` en su lugar:
*src/env.d.ts*

```ts
interface Window {  myFunction(): boolean;}
```

### Agregar atributos no estándar <a id="agregar-atributos-no-estándar"></a>
[Sección titulada «Agregar atributos no estándar»](#agregar-atributos-no-estándar)

Es posible que quieras definir un tipo para atributos personalizados o CSS. Puedes extender las definiciones predeterminadas de JSX para añadir atributos no estándar redeclarando el namespace `astroHTML.JSX` en un archivo `.d.ts`.
*src/env.d.ts*

```ts
declare namespace astroHTML.JSX {  interface HTMLAttributes {    'data-count'?: number;    'data-label'?: string;  }
  // Agrega una propiedad CSS personalizada al objeto de estilo  interface CSSProperties {    '--theme-color'?: 'black' | 'white';  }}
```

### Uso de importaciones <a id="uso-de-importaciones"></a>
[Sección titulada «Uso de importaciones»](#uso-de-importaciones)

Es posible que quieras extender los tipos globales reutilizando tipos declarados en otras partes de tu proyecto o procedentes de una librería externa. Para ello, usa [importaciones dinámicas](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import):
*src/env.d.ts*

```ts
type Product = {  id: string;  name: string;  price: number;};
declare namespace App {  interface Locals {    orders: Map<string, Product[]>    session: import('./lib/server/session').Session | null;    user: import('mi-lib-externa').User;  }}
```

Un archivo `.d.ts` es una declaración de [módulo ambiental](https://www.typescriptlang.org/docs/handbook/modules/reference.html#ambient-modules). Aunque su sintaxis es similar a la de los módulos ES, estos archivos no permiten importaciones ni exportaciones de nivel superior. Si TypeScript encuentra uno, el archivo se considerará una [ampliación de módulo](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#module-augmentation) y esto romperá tus tipos globales.
## Propiedades de componente <a id="propiedades-de-componente"></a>
[Sección titulada «Propiedades de componente»](#propiedades-de-componente)

Astro permite definir las propiedades de tus componentes con TypeScript. Para activarlo, añade una interfaz `Props` de TypeScript a la cabezera de tu componente. Se puede uasr una instrucción `export`, aunque no es necesario. La  buscará automáticamente la interfaz `Props` y te proporcionará la compatibilidad adecuada con TypeScript cuando uses ese componente dentro de otra plantilla.
*src/components/HelloProps.astro*

```text
---interface Props {  name: string;  greeting?: string;}
const { greeting = 'Hola', name } = Astro.props;---<h2>{greeting}, {name}!</h2>
```

### Patrones habituales de tipos de propiedades <a id="patrones-habituales-de-tipos-de-propiedades"></a>
[Sección titulada «Patrones habituales de tipos de propiedades»](#patrones-habituales-de-tipos-de-propiedades)

- Si tu componente no admite propiedades ni contenido en slots, puedes usar `` type Props = Record<string, never> ``.
- Si tu componente debe recibir elementos hijos en su slot predeterminado, puedes garantizarlo usando `` type Props = { children: any; }; ``.

## Utilidades de tipos <a id="utilidades-de-tipos"></a>
[Sección titulada «Utilidades de tipos»](#utilidades-de-tipos)


	**Agregado en:**
	`astro@1.6.0`
Astro incluye algunos tipos de utilidades integrados para patrones comunes de tipos de propiedades. Están disponibles en el punto `astro/types` .
### Atributos HTML integrados <a id="atributos-html-integrados"></a>
[Sección titulada «Atributos HTML integrados»](#atributos-html-integrados)

Astro proporciona el tipo `HTMLAttributes` para verificar que el código HTML utiliza atributos válidos. Puedes usar estos tipos para ayudarte a crear las propiedades de los componentes.
Por ejemplo, si estuvieras creando un componente `<Link>`, podrías hacer lo siguiente para reflejar los atributos HTML predeterminados de las etiquetas `<a>` en los tipos de propiedades de tu componente.
*src/components/Link.astro*

```text
---import type { HTMLAttributes } from 'astro/types';
// usa un `type`type Props = HTMLAttributes<'a'>;
// o extiende con una `interface`interface Props extends HTMLAttributes<'a'> {  myProp?: boolean;}
const { href, ...attrs } = Astro.props;---<a href={href} {...attrs}>  <slot /></a>
```

### Tipo `ComponentProps` <a id="tipo-componentprops"></a>
[Sección titulada «Tipo ComponentProps»](#tipo-componentprops)


	**Agregado en:**
	`astro@4.3.0`
Esta exportación de tipo te permite hacer referencia a los `Props` que acepta otro componente, aunque dicho componente no exporte directamente ese tipo de `Props`.
El siguiente ejemplo muestra cómo usar la utilidad `ComponentProps` de `astro/types` para hacer referencia a los tipos de `Props` de un componente `` <Button /> ``:
*src/pages/index.astro*

```text
---import type { ComponentProps } from 'astro/types';import Button from './Button.astro';
type ButtonProps = ComponentProps<typeof Button>;---
```

### Tipo polimórfico <a id="tipo-polimórfico"></a>
[Sección titulada «Tipo polimórfico»](#tipo-polimórfico)


	**Agregado en:**
	`astro@2.5.0`
Astro incluye una herramienta que facilita la creación de componentes capaces de renderizarse como diferentes elementos HTML con total seguridad de tipos. Esto resulta útil para componentes como `<Link>`, que pueden renderizarse como `<a>` o como `<button>`, dependiendo de las propiedades que se les pasen.
El siguiente ejemplo implementa un componente polimórfico y totalmente tipado que puede representarse como cualquier elemento HTML. Se usa el tipo [`HTMLTag`](#atributos-html-integrados) para garantizar que la propiedad `as` sea un elemento HTML válido.
```text
---import type { HTMLTag, Polymorphic } from 'astro/types';
type Props<Tag extends HTMLTag> = Polymorphic<{ as: Tag }>;
const { as: Tag, ...props } = Astro.props;---<Tag {...props} />
```

### Inferir tipos de `getStaticPaths()` <a id="inferir-tipos-de-getstaticpaths"></a>
[Sección titulada «Inferir tipos de getStaticPaths()»](#inferir-tipos-de-getstaticpaths)


	**Agregado en:**
	`astro@2.1.0`
Astro incluye funciones auxiliares para trabajar con los tipos devueltos por la función [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths) para rutas dinámicas.
Puedes obtener el tipo de [`Astro.params` (EN)](/es/reference/api-reference/#params) con `InferGetStaticParamsType` y el tipo de [`Astro.props` (EN)](/es/reference/api-reference/#props) con `InferGetStaticPropsType`, o bien puedes usar `GetStaticPaths` para deducir ambos a la vez:
*src/pages/posts/\[...id\].astro*

```text
---import type {  InferGetStaticParamsType,  InferGetStaticPropsType,  GetStaticPaths,} from 'astro';import { getCollection } from 'astro:content';
export const getStaticPaths = (async () => {  const posts = await getCollection('blog');  return posts.map((post) => {    return {      params: { id: post.id },      props: { draft: post.data.draft, title: post.data.title },    };  });}) satisfies GetStaticPaths;
type Params = InferGetStaticParamsType<typeof getStaticPaths>;type Props = InferGetStaticPropsType<typeof getStaticPaths>;
const { id } = Astro.params;//                   ^? { id: string; }
const { title } = Astro.props;//                      ^? { draft: boolean; title: string; }---
```

## Verificación de tipos <a id="verificación-de-tipos"></a>
[Sección titulada «Verificación de tipos»](#verificación-de-tipos)

Para ver los errores de tipos en tu editor, asegúrate de tener instalada la . Ten en cuenta que los comandos `` astro start `` y `` astro build `` compilarán el código con esbuild, pero no realizarán ninguna comprobación de tipos. Para evitar que tu código se compile si contiene errores de TypeScript, modifica tu script “build” dentro de `package.json` de la siguiente manera:
*package.json*

```json
{  "scripts": {    "build": "astro build",    "build": "astro check && astro build",  },}
```
Lee más sobre [las importaciones de archivos \`.ts](/es/guides/imports/#typescript) en Astro.
Lee más sobre la [configuración de TypeScript](https://www.typescriptlang.org/tsconfig/).

## Solución de problemas <a id="solución-de-problemas"></a>
[Sección titulada «Solución de problemas»](#solución-de-problemas)

### Errores al escribir en varios frameworks JSX al mismo tiempo <a id="errores-al-escribir-en-varios-frameworks-jsx-al-mismo-tiempo"></a>
[Sección titulada «Errores al escribir en varios frameworks JSX al mismo tiempo»](#errores-al-escribir-en-varios-frameworks-jsx-al-mismo-tiempo)

Pueden surgir problemas al usar varios frameworks JSX en un mismo proyecto, ya que cada uno de ellos requiere una configuración diferente y, en ocasiones, contradictoria, en el archivo `tsconfig.json`.
**Solución**: Configura el [`jsxImportSource`](https://www.typescriptlang.org/tsconfig#jsxImportSource) como `react` (por defecto), `preact` o `solid-js`, dependiendo del framework que uses con más frecuencia. A continuación, usa un [comentario pragma](https://www.typescriptlang.org/docs/handbook/jsx.html#configuring-jsx) dentro de cualquier archivo conflictivo que provenga de otro framework.
Para la configuración predeterminada de `` jsxImportSource: react ``, se haría lo siguiente:
```jsx
// Para Preact/** @jsxImportSource preact */
// Para Solid/** @jsxImportSource solid-js */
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