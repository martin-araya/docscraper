---
title: Pruebas | Docs
source_url: https://docs.astro.build/es/guides/testing
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.355454Z'
content_hash: 951dbb01b3da3824d9ac7cf418e5ccd941f9b45970a8d1835eb48106c0b0e770
breadcrumbs: []
parent: null
order: 158
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.355454+00:00'
---

# Pruebas <a id="_top"></a>

Las pruebas te ayudan a escribir y mantener código de Astro funcional. Astro admite muchas herramientas populares para pruebas unitarias, pruebas de componentes y pruebas de extremo a extremo (end-to-end), incluyendo Jest, Mocha, Jasmine, [Cypress](https://cypress.io) y [Playwright](https://playwright.dev). Incluso puedes instalar bibliotecas de prueba específicas de cada framework, como React Testing Library, para probar los componentes de tu framework de interfaz de usuario (UI).
Los frameworks de prueba te permiten definir **afirmaciones** (assertions) o **expectativas** sobre cómo debería comportarse tu código en situaciones específicas, para luego compararlas con el comportamiento real de tu código actual.
## Pruebas unitarias y de integración <a id="pruebas-unitarias-y-de-integración"></a>
[Sección titulada «Pruebas unitarias y de integración»](#pruebas-unitarias-y-de-integración)

### Vitest <a id="vitest"></a>
[Sección titulada «Vitest»](#vitest)

Un framework de pruebas unitarias nativo de Vite con soporte para ESM, TypeScript y JSX impulsado por esbuild.
Utiliza el helper `getViteConfig()` de Astro en tu [archivo de configuración `vitest.config.ts`](https://vitest.dev/config/) para configurar Vitest con los ajustes de tu proyecto de Astro:
*vitest.config.ts*

```js
/// <reference types="vitest/config" />import { getViteConfig } from 'astro/config';
export default getViteConfig({  test: {    // Opciones de configuración de Vitest  },});
```

Por defecto, `getViteConfig()` intentará cargar un archivo de configuración de Astro en tu proyecto y aplicarlo al entorno de pruebas.
A partir de Astro 4.8, si necesitas personalizar la configuración de Astro aplicada en tus pruebas, pasa un segundo argumento a `getViteConfig()`:
```js
export default getViteConfig(  { test: { /* Opciones de configuración de Vitest */ } },  {    site: 'https://example.com/',    trailingSlash: 'always',  },);
```

Consulta la [plantilla de inicio de Astro + Vitest](https://github.com/withastro/astro/tree/latest/examples/with-vitest) en GitHub.
#### Vitest y la Container API <a id="vitest-y-la-container-api"></a>
[Sección titulada «Vitest y la Container API»](#vitest-y-la-container-api)


	**Agregado en:**
	`astro@4.9.0`
Puedes probar componentes de Astro de forma nativa utilizando la [container API (EN)](/es/reference/container-reference/). Primero, configura [`vitest` como se explicó anteriormente](#vitest), y luego crea un archivo `.test.js` para probar tu componente:
*example.test.js*

```js
import { experimental_AstroContainer as AstroContainer } from 'astro/container';import { expect, test } from 'vitest';import Card from '../src/components/Card.astro';
test('Card with slots', async () => {  const container = await AstroContainer.create();  const result = await container.renderToString(Card, {    slots: {      default: 'Card content',    },  });
  expect(result).toContain('This is a card');  expect(result).toContain('Card content');});
```

## Pruebas de extremo a extremo <a id="pruebas-de-extremo-a-extremo"></a>
[Sección titulada «Pruebas de extremo a extremo»](#pruebas-de-extremo-a-extremo)

### Playwright <a id="playwright"></a>
[Sección titulada «Playwright»](#playwright)

Playwright es un framework de pruebas de extremo a extremo para aplicaciones web modernas. Utiliza la API de Playwright en JavaScript o TypeScript para probar tu código de Astro en todos los motores de renderizado modernos, incluidos Chromium, WebKit y Firefox.
#### Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

Puedes comenzar y ejecutar tus pruebas utilizando la [extensión de VS Code](https://playwright.dev/docs/getting-started-vscode).
Como alternativa, puedes instalar Playwright en tu proyecto de Astro utilizando el gestor de paquetes de tu preferencia. Sigue los pasos de la CLI para elegir JavaScript/TypeScript, nombrar tu carpeta de pruebas y añadir un flujo de trabajo opcional de GitHub Actions.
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
npm init playwright@latest
```

*Ventana de terminal*

```shell
pnpm create playwright
```

*Ventana de terminal*

```shell
yarn create playwright
```

#### Crea tu primera prueba de Playwright <a id="crea-tu-primera-prueba-de-playwright"></a>
[Sección titulada «Crea tu primera prueba de Playwright»](#crea-tu-primera-prueba-de-playwright)

1. Elige una página para probar. Este ejemplo probará la página de ejemplo `index.astro` a continuación.

*src/pages/index.astro*

```html
------<html lang="en">  <head>    <title>Astro is awesome!</title>    <meta name="description" content="Pull content from anywhere and serve it fast with Astro's next-gen islands architecture." />  </head>  <body></body></html>
```
2. Crea una nueva carpeta y añade el siguiente archivo de prueba en `src/test`. Copia y pega la siguiente prueba en el archivo para verificar que la información meta de la página sea correcta. Actualiza el valor del `<title>` de la página para que coincida con la página que estás probando.

*src/test/index.spec.ts*

```jsx
import { test, expect } from '@playwright/test';
test('meta is correct', async ({ page }) => {  await page.goto("http://localhost:4321/");
  await expect(page).toHaveTitle('Astro is awesome!');});
```

#### Ejecutar tus pruebas de Playwright <a id="ejecutar-tus-pruebas-de-playwright"></a>
[Sección titulada «Ejecutar tus pruebas de Playwright»](#ejecutar-tus-pruebas-de-playwright)

Puedes ejecutar una sola prueba o varias pruebas a la vez, evaluando uno o múltiples navegadores. Por defecto, los resultados de tus pruebas se mostrarán en la terminal. Opcionalmente, puedes abrir el HTML Test Reporter para ver un informe completo y filtrar los resultados de las pruebas.
1. Para ejecutar nuestra prueba del ejemplo anterior usando la línea de comandos, utiliza el comando `test`. Opcionalmente, incluye el nombre del archivo para ejecutar solo esa prueba:

*Ventana de terminal*

```sh
npx playwright test index.spec.ts
```
2. Para ver el reporte HTML completo de las pruebas, ábrelo usando el siguiente comando:

*Ventana de terminal*

```sh
npx playwright show-report
```

##### Avanzado: Iniciar un servidor web de desarrollo durante las pruebas <a id="avanzado-iniciar-un-servidor-web-de-desarrollo-durante-las-pruebas"></a>
[Sección titulada «Avanzado: Iniciar un servidor web de desarrollo durante las pruebas»](#avanzado-iniciar-un-servidor-web-de-desarrollo-durante-las-pruebas)

También puedes hacer que Playwright inicie tu servidor cuando ejecutes tu script de pruebas utilizando la opción [`webServer`](https://playwright.dev/docs/test-webserver) en el archivo de configuración de Playwright.
Aquí tienes un ejemplo de la configuración y los comandos requeridos al usar npm:
1. Añade un script de prueba a tu archivo `package.json` en la raíz del proyecto, como `` "test:e2e": "playwright test" ``.
2. En `playwright.config.ts`, añade el objeto `webServer` y actualiza el valor del comando a `` npm run preview ``.

*playwright.config.ts*

```js
import { defineConfig } from '@playwright/test';
export default defineConfig({  webServer: {    command: 'npm run preview',    url: 'http://localhost:4321/',    timeout: 120 * 1000,    reuseExistingServer: !process.env.CI,  },  use: {    baseURL: 'http://localhost:4321/',  },});
```
3. Ejecuta `` npm run build ``, y luego ejecuta `` npm run test:e2e `` para correr las pruebas de Playwright.

Puedes encontrar más información sobre Playwright en los siguientes enlaces:
- [Primeros pasos con Playwright](https://playwright.dev/docs/intro)
- [Usar un servidor de desarrollo](https://playwright.dev/docs/test-webserver#configuring-a-web-server)

### Cypress <a id="cypress"></a>
[Sección titulada «Cypress»](#cypress)

Cypress es una herramienta de pruebas de front-end creada para la web moderna. Cypress te permite escribir pruebas de extremo a extremo para tu sitio de Astro.
#### Instalación <a id="instalación-1"></a>
[Sección titulada «Instalación»](#instalación-1)

Puedes instalar Cypress utilizando el gestor de paquetes de tu preferencia. Esto instalará Cypress localmente como una dependencia de desarrollo en tu proyecto.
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
npm install cypress --save-dev
```

*Ventana de terminal*

```shell
pnpm add --save-dev cypress
```

*Ventana de terminal*

```shell
yarn add cypress --dev
```

#### Configuración <a id="configuración"></a>
[Sección titulada «Configuración»](#configuración)

En la raíz de tu proyecto, crea un archivo `cypress.config.js` con el siguiente contenido:
*cypress.config.js*

```js
import { defineConfig } from 'cypress'
export default defineConfig({  e2e: {    supportFile: false  }})
```

#### Crea tu primera prueba de Cypress <a id="crea-tu-primera-prueba-de-cypress"></a>
[Sección titulada «Crea tu primera prueba de Cypress»](#crea-tu-primera-prueba-de-cypress)

1. Elige una página para probar. Este ejemplo probará la página de ejemplo `index.astro` a continuación.

*src/pages/index.astro*

```html
------<html lang="en">  <head>    <title>Astro is awesome!</title>    <meta name="description" content="Pull content from anywhere and serve it fast with Astro's next-gen islands architecture." />  </head>  <body>  <h1>Hello world from Astro</h1>  </body></html>
```
2. Crea un archivo `index.cy.js` en la carpeta `cypress/e2e`. Utiliza la siguiente prueba en el archivo para verificar que el título y el encabezado de la página sean correctos.

*cypress/e2e/index.cy.js*

```js
it('titles are correct', () => {  const page = cy.visit('http://localhost:4321');
  page.get('title').should('have.text', 'Astro is awesome!')  page.get('h1').should('have.text', 'Hello world from Astro');});
```

#### Ejecutar tus pruebas de Cypress <a id="ejecutar-tus-pruebas-de-cypress"></a>
[Sección titulada «Ejecutar tus pruebas de Cypress»](#ejecutar-tus-pruebas-de-cypress)

Cypress se puede ejecutar desde la línea de comandos o desde la aplicación de Cypress (Cypress App). La aplicación proporciona una interfaz visual para ejecutar y depurar tus pruebas.
Primero, inicia el servidor de desarrollo para que Cypress pueda acceder a tu sitio en vivo.
Para ejecutar nuestra prueba del ejemplo anterior mediante la línea de comandos, ejecuta el siguiente comando:
*Ventana de terminal*

```shell
npx cypress run
```

Alternativamente, para ejecutar la prueba utilizando la aplicación de Cypress, ejecuta el siguiente comando:
*Ventana de terminal*

```shell
npx cypress open
```

Una vez iniciada la aplicación de Cypress, elige **E2E Testing**, luego selecciona el navegador que se utilizará para ejecutar las pruebas.
Una vez finalizada la ejecución de la prueba, deberías ver marcas de verificación verdes en la salida confirmando que tu prueba pasó:
*Salida de npx cypress run*

```shell
Running:  index.cy.js                                                                     (1 of 1)
✓ titles are correct (107ms)
passing (1s)
```

#### Siguientes pasos <a id="siguientes-pasos"></a>
[Sección titulada «Siguientes pasos»](#siguientes-pasos)

Puedes encontrar más información sobre Cypress en los siguientes enlaces:
- [Introducción a Cypress](https://docs.cypress.io/guides/core-concepts/introduction-to-cypress)
- [Probar tu aplicación](https://docs.cypress.io/guides/end-to-end-testing/testing-your-app)

### NightwatchJS <a id="nightwatchjs"></a>
[Sección titulada «NightwatchJS»](#nightwatchjs)

Nightwatch.js es un framework de automatización de pruebas con un potente conjunto de herramientas para escribir, ejecutar y depurar tus pruebas en la web con soporte integrado para todos los principales navegadores y sus equivalentes móviles, así como aplicaciones móviles nativas.
#### Instalación <a id="instalación-2"></a>
[Sección titulada «Instalación»](#instalación-2)

Puedes instalar NightwatchJS en tu proyecto de Astro utilizando el gestor de paquetes de tu preferencia. Sigue los pasos de la CLI para elegir JavaScript/TypeScript, nombrar tu carpeta de pruebas y seleccionar si deseas incluir o no pruebas de componentes y pruebas en navegadores móviles.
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

```shell
npm init nightwatch@latest
```

*Ventana de terminal*

```shell
pnpm create nightwatch
```

*Ventana de terminal*

```shell
yarn create nightwatch
```

#### Crea tu primera prueba de Nightwatch <a id="crea-tu-primera-prueba-de-nightwatch"></a>
[Sección titulada «Crea tu primera prueba de Nightwatch»](#crea-tu-primera-prueba-de-nightwatch)

1. Elige una página para probar. Este ejemplo probará la página de ejemplo `index.astro` a continuación.

*src/pages/index.astro*

```html
------<html lang="en">  <head>    <title>Astro is awesome!</title>    <meta name="description" content="Pull content from anywhere and serve it fast with Astro's next-gen islands architecture." />  </head>  <body></body></html>
```
2. Crea una nueva carpeta `src/test/` y añade el siguiente archivo de prueba:

*src/test/index.js*

```js
describe('Astro testing with Nightwatch', function () {    before(browser => browser.navigateTo('http://localhost:4321/'));
    it("check that the title is correct", function (browser) {        browser.assert.titleEquals('Astro is awesome!')    });
    after(browser => browser.end());});
```

#### Ejecutar tus pruebas de NightwatchJS <a id="ejecutar-tus-pruebas-de-nightwatchjs"></a>
[Sección titulada «Ejecutar tus pruebas de NightwatchJS»](#ejecutar-tus-pruebas-de-nightwatchjs)

Puedes ejecutar una sola prueba o varias pruebas a la vez, evaluando uno o múltiples navegadores. Por defecto, los resultados de tus pruebas se mostrarán en la terminal. Opcionalmente, puedes abrir el HTML Test Reporter para ver un informe completo y filtrar los resultados de las pruebas.
Puedes ejecutar las pruebas con la [extensión de VS Code de NightwatchJS](https://marketplace.visualstudio.com/items?itemName=browserstackcom.nightwatch) o usando los siguientes pasos de la CLI:
1. Para ejecutar todas las pruebas, ingresa el siguiente comando en la terminal. Opcionalmente, incluye el nombre del archivo para ejecutar solo esa prueba:

Además, puedes ejecutar las pruebas en un navegador específico utilizando el argumento de la CLI `--environment` o `-e`. Si no tienes instalado el navegador correspondiente, Nightwatch intentará configurarlo por ti usando [Selenium Manager](https://www.selenium.dev/blog/2022/introducing-selenium-manager/):

*Ventana de terminal*

```sh
npx nightwatch test/index.js
```

*Ventana de terminal*

```sh
npx nightwatch test/index.ts -e firefox
```
2. Para ver el informe HTML completo de las pruebas, ábrelo usando el siguiente comando:

*Ventana de terminal*

```sh
npx nightwatch test/index.ts --open
```

Puedes encontrar más información sobre NightwatchJS en los siguientes enlaces:
- [Introducción a Nightwatch](https://nightwatchjs.org/guide/overview/what-is-nightwatch.html)
- [Pruebas con Nightwatch](https://nightwatchjs.org/guide/writing-tests/introduction.html)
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