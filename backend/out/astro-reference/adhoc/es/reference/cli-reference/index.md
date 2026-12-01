---
title: Comandos CLI | Docs
source_url: https://docs.astro.build/es/reference/cli-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:59.326467Z'
content_hash: 1991e350f719da58dcd643992185b3fe026e543c5a4bddeb5a8b3e043fe45a03
breadcrumbs: []
parent: null
order: 4
license: null
source_type: file
extracted_at: '2026-11-30T21:39:59.326467+00:00'
---

# Comandos CLI <a id="_top"></a>

Puedes utilizar la interfaz de línea de comandos (CLI) que ofrece Astro para desarrollar, construir y previsualizar tu proyecto desde el terminal.
### Comandos `astro` <a id="comandos-astro"></a>
[Sección titulada «Comandos astro»](#comandos-astro)

Usa la CLI ejecutando uno de los **comandos** documentados en esta página con tu gestor de paquetes preferido, opcionalmente seguido de cualquier **opción**. Las opciones personalizan el comportamiento del comando.
Uno de los comandos que más vas a usar es `` astro dev ``. Este comando inicia el servidor de desarrollo y te da una vista previa en tiempo real, que se actualiza automáticamente en el navegador mientras trabajas:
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
# inicia el servidor de desarrollonpx astro dev
```

*Ventana de terminal*

```shell
# inicia el servidor de desarrollopnpm astro dev
```

*Ventana de terminal*

```shell
# inicia el servidor de desarrolloyarn astro dev
```

Puedes escribir `` astro --help `` en el terminal para mostrar una lista de todos los comandos disponibles:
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
npx astro --help
```

*Ventana de terminal*

```shell
pnpm astro --help
```

*Ventana de terminal*

```shell
yarn astro --help
```

El siguiente mensaje aparecerá en el terminal:
*Ventana de terminal*

```bash
astro [command] [...flags]
Commands              add  Add an integration.            build  Build your project and write it to disk.            check  Check your project for errors.       create-key  Create a cryptography key              dev  Start the development server.             docs  Open documentation in your web browser.             info  List info about your current Astro setup.          preview  Preview your build locally.             sync  Generate TypeScript types for all Astro modules.      preferences  Configure user preferences.        telemetry  Configure telemetry settings.
Global Flags  --config <path>  Specify your config file.    --root <path>  Specify your project root folder.     --site <url>  Specify your project site.--base <pathname>  Specify your project base.        --verbose  Enable verbose logging.         --silent  Disable all logging.        --version  Show the version number and exit.           --help  Show this help message.           --json  Enables JSON logging.
```

Puedes escribir la opción `--help` seguidamente de cualquier comando para obtener toda la lista de opciones para ese comando.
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
# muestra una lista de todas las opciones para el comando `dev`npm run dev -- --help
```

*Ventana de terminal*

```shell
# muestra una lista de todas las opciones para el comando `dev`pnpm dev --help
```

*Ventana de terminal*

```shell
# muestra una lista de todas las opciones para el comando `dev`yarn dev --help
```

El siguiente mensaje aparecerá en el terminal:
*Ventana de terminal*

```bash
astro dev [command] [...flags]
Commands                    stop  Stop a running background dev server.                  status  Check if a dev server is running.         logs [--follow]  View logs from a background dev server.
Flags            --background  Start the dev server as a background process.                  --mode  Specify the mode of the project. Defaults to "development".                  --port  Specify which port to run on. Defaults to 4321.                  --host  Listen on all addresses, including LAN and public addresses. --host <custom-address>  Expose on a network IP address at <custom-address>                  --open  Automatically open the app in the browser on server start                 --force  Clear the content layer cache, forcing a full rebuild.           --ignore-lock  Start the dev server even if another one is already running, without checking or writing the lock file.         --allowed-hosts  Specify a comma-separated list of allowed hosts or allow any hostname.             --help (-h)  See all available flags.
```

### `package.json` scripts <a id="packagejson-scripts"></a>
[Sección titulada «package.json scripts»](#packagejson-scripts)

También puedes usar scripts en el archivo `package.json` para crear abreviaciones de estos comandos. Utilizando un script puedes permitirte utilizar el mismo que utilizas en otros proyectos como por ejemplo `` npm run build ``.
Los comandos más comunes de `astro` (`` astro dev ``, `` astro build ``, and `` astro preview ``) son añadidos automáticamente cuando creas el proyecto usando [el asistente de instalación `` create astro ``](/es/install-and-setup/).
Cuando estés siguiendo las instrucciones para [instalar Astro manualmente](/es/install-and-setup/#configuraci%C3%B3n-manual), se indica que añadas estos scripts por tu cuenta. También puedes añadir manualmente más scripts a la lista para cualquier comando que utilices con frecuencia.
*package.json*

```json
{  "scripts": {    "dev": "astro dev",    "build": "astro build",    "preview": "astro preview"  }}
```

Principalmente, usarás el comando `astro` o los scripts que los ejecutan sin opciones. Añade opciones a un comando cuando quieras modificar su comportamiento. Por ejemplo, es posible que quieras iniciar el servidor de desarrollo en un puerto diferente o compilar tú con registros para depuración.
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

```shell
# ejecuta el servidor de desarrollo usando el puerto 8080 con el script `dev` del `package.json`npm run dev -- --port 8080
# compila tu sitio con registros con el script `build` del `package.json`npm run build -- --verbose
```

*Ventana de terminal*

```shell
# ejecuta el servidor de desarrollo usando el puerto 8080 con el script `dev` del `package.json`pnpm dev --port 8080
# compila tu sitio con registros con el script `build` del `package.json`pnpm build --verbose
```

*Ventana de terminal*

```shell
# ejecuta el servidor de desarrollo usando el puerto 8080 con el script `dev` del `package.json`yarn dev --port 8080
# compila tu sitio con registros con el script `build` del `package.json`yarn build --verbose
```

## `` astro dev `` <a id="astro-dev"></a>
[Sección titulada «astro dev»](#astro-dev)

Ejecuta el servidor de desarrollo de Astro. Es un servidor HTTP local que no incluye recursos. Utiliza el Reemplazo de Módulos en Caliente (HMR) para actualizar tu navegador mientras guardas tus cambios en tu editor.
Los siguientes atajos de teclado pueden usarse en el terminal donde se encuentra ejecutado el servidor de desarrollo de Astro:
- `` s + enter `` para sincronizar los datos de la capa de contenido (contenido y tipos).
- `` o + enter `` para abrir tu web Astro en el navegador.
- `` q + enter `` para detener el servidor de desarrollo.

El comando se puede combinar con [opciones comunes](#opciones-comunes) y [subcomandos comunes](#subcomandos-comunes) para controlar más la experiencia de desarrollo.
## `` astro build `` <a id="astro-build"></a>
[Sección titulada «astro build»](#astro-build)

Compila tu sitio para desplegar. Por defecto, esto va a generar archivos estáticos y colocarlos en la carpeta `dist/`. Si alguna ruta se [renderiza bajo demanda](/es/guides/on-demand-rendering/), esto va a generar los archivos necesarios de servidor para servir la página.
### Opciones

Los comandos aceptan [opciones comunes](#opciones-comunes) y las siguientes opciones adicionales:
#### `--devOutput` <a id="--devoutput"></a>
[Sección titulada «--devOutput»](#--devoutput)


	**Agregado en:**
	`astro@5.0.0`
Genera una compilación similar a `` astro dev ``. Esto puede ser útil para depurar errores durante la compilación, ya que muestra información adicional de depuración.
#### `--timings` <a id="--timings"></a>
[Sección titulada «--timings»](#--timings)


	**Agregado en:**
	`astro@7.4.0`
	Nuevo
Muestra un resumen de cómo se distribuyó el tiempo durante el proceso de compilación, una vez finaliza. El informe cubre la fase de compilación, plug-ins Vite, el procesamiento de Markdown y el resaltado de sintaxis, renderizado de páginas, optimización de imágenes e integración de hooks.
## `` astro preview `` <a id="astro-preview"></a>
[Sección titulada «astro preview»](#astro-preview)

Inicia un servidor local para mostrar el contenido de tu carpeta estática (`dist/` por defecto) creada al ejecutar `` astro build ``.
Este comando te permite previsualizar tu sitio localmente [después de compilar](#astro-build) para encontrar errores de compilación antes de ser desplegada. No está diseñada para ser ejecutada en producción. Para ayuda con el alojamiento en producción, echa un vistazo a nuestra guía en [Despliega tu sitio Astro](/es/guides/deploy/).
Los siguientes atajos de teclado pueden usarse en el terminal donde se encuentra ejecutado el servidor de previsualización de Astro:
- `o` + `enter` para abrir tu web Astro en el navegador.
- `q` + `enter` para detener el servidor de previsualización.

El comando se puede combinar con [opciones comunes](#opciones-comunes) y [subcomandos comunes](#subcomandos-comunes) para controlar más la experiencia de previsualización.
## `` astro check `` <a id="astro-check"></a>
[Sección titulada «astro check»](#astro-check)

Ejecuta un diagnóstico (como por ejemplo comprobación de tipos en los archivos `.astro`) en tu proyecto y muestra los errores en la consola. Si se encuentra algún error durante el proceso, se detendrá con el código **1**.
Este comando está pensado para utilizarse en flujos de trabajo CI.
### Opciones

Utiliza estas opciones para modificar el comportamiento de los comandos.
#### `--watch` <a id="--watch"></a>
[Sección titulada «--watch»](#--watch)

El comando va a estar atento a cualquier cambio en tu proyecto e informará de cualquier error.
#### `` --root <path-to-dir> `` <a id="--root-path-to-dir"></a>
[Sección titulada «--root \<path-to-dir\>»](#--root-path-to-dir)

Especifica un directorio raíz diferente para la revisión. Por defecto, utilizará el directorio actual.
#### `` --tsconfig <path-to-file> `` <a id="--tsconfig-path-to-file"></a>
[Sección titulada «--tsconfig \<path-to-file\>»](#--tsconfig-path-to-file)

Especifica manualmente un archivo `tsconfig.json` . Si no se proporciona ninguno, Astro intentará encontrar la configuración o deducirá automáticamente la configuración del proyecto.
#### `` --minimumFailingSeverity <error|warning|hint> `` <a id="--minimumfailingseverity-errorwarninghint"></a>
[Sección titulada «--minimumFailingSeverity \<error|warning|hint\>»](#--minimumfailingseverity-errorwarninghint)

Especifica el nivel mínimo de gravedad necesario para detener el proceso. Por defecto es `error`.
Por ejemplo, ejecutando `` astro check --minimumFailingSeverity warning `` hará que el comando se detenga si hay algún error o advertencias detectadas.
#### `` --minimumSeverity <error|warning|hint> `` <a id="--minimumseverity-errorwarninghint"></a>
[Sección titulada «--minimumSeverity \<error|warning|hint\>»](#--minimumseverity-errorwarninghint)

Especifica la gravedad mínima para la compilación. Por defecto es `hint`.
Por ejemplo, ejecutando `` astro check --minimumSeverity warning `` muestra los errores y advertencias, pero no los consejos.
#### `--preserveWatchOutput` <a id="--preservewatchoutput"></a>
[Sección titulada «--preserveWatchOutput»](#--preservewatchoutput)

Especifica no borrar las revisiones entre comprobaciones en el modo supervisión.
#### `--noSync` <a id="--nosync"></a>
[Sección titulada «--noSync»](#--nosync)

Especifica no ejecutar `` astro sync `` al acabar de revisar el proyecto.
Lee más acerca del [tipado en Astro](/es/guides/typescript/#verificaci%C3%B3n-de-tipos).
## `` astro sync `` <a id="astro-sync"></a>
[Sección titulada «astro sync»](#astro-sync)


	**Agregado en:**
	`astro@2.0.0`
Genera los tipos de TypeScript de todos los módulos Astro. Esto crea un [`.astro/types.d.ts` file](/es/guides/typescript/#configuraci%C3%B3n) para la inferencia de tipos y define módulos para las funcionalidades que dependen de los tipos generados:
- El módulo `astro:content` para la [API de Colección de Contenidos (EN)](/es/guides/content-collections/).
- El módulo `astro:env` para las [Variables de Entorno](/es/guides/environment-variables/).
- El módulo `astro:actions` para [Acciones de Astro](/es/guides/actions/)

## `` astro add `` <a id="astro-add"></a>
[Sección titulada «astro add»](#astro-add)

Añade la integración a tu configuración. Lee más en [integraciones de Astro](/es/guides/integrations/#configuraci%C3%B3n-autom%C3%A1tica-de-integraciones).
## `` astro docs `` <a id="astro-docs"></a>
[Sección titulada «astro docs»](#astro-docs)

Abre el sitio web de Astro Docs directamente desde el terminal.
## `` astro info `` <a id="astro-info"></a>
[Sección titulada «astro info»](#astro-info)

Proporciona información útil sobre el entorno actual de Astro. Resulta especialmente útil para aportar información al abrir una incidencia.
*Ventana de terminal*

```shell
astro info
```

Ejemplo de salida:
```plaintext
Astro                    v5.14.1Vite                     v6.3.6Node                     v22.17.1System                   macOS (arm64)Package Manager          npmOutput                   staticAdapter                  noneIntegrations             @astrojs/starlight (v0.35.3)
```

### Opciones

Utiliza estas opciones para modificar el comportamiento del comando.
#### `--copy` <a id="--copy"></a>
[Sección titulada «--copy»](#--copy)

El comando copiará el resultado en el portapapeles sin mostrarse.
## `` astro preferences `` <a id="astro-preferences"></a>
[Sección titulada «astro preferences»](#astro-preferences)

Gestiona las preferencias de usuario mediante el comando `` astro preferences ``. Las preferencias de usuario son específicas para cada usuario de Astro; a diferencia del archivo `astro.config.mjs`, que modifica el comportamiento para todas las personas que trabajan en un proyecto.
Las preferencias de usuario están limitadas al proyecto actual por defecto, se guardan en un archivo local en `.astro/settings.json`.
Usando la opción `--global`, las preferencias de usuario pueden aplicarse a todos los proyectos de Astro en la máquina actual. Las preferencias globales se almacenan en una ubicación específica del sistema operativo.
### Preferencias Disponibles

- `devToolbar` — Habilita o deshabilita la barra de herramientas de desarrollo en el navegador. (Por defecto: `true`)
- `checkUpdates` — Habilita o deshabilita la comprobación automática de actualizaciones para la CLI de Astro. (Por defecto: `true`)

El comando `list` muestra la configuración actual de todas las preferencias de usuario configurables. También admite una salida en formato `--json`.
*Ventana de terminal*

```shell
astro preferences list
```

Ejemplo de salida en la terminal:
```mermaid
block-beta
columns 2
  h_0["<b>Preference</b>"]
  h_1["<b>Value</b>"]
  c_0_0["devToolbar.enabled"]
  c_0_1["true"]
  c_1_0["checkUpdates.enabled"]
  c_1_1["true"]
```

| Preference | Value |
|---|---|
| devToolbar.enabled | true |
| checkUpdates.enabled | true |


Puedes `enable`, `disable`, o `reset` las preferencias a su valor por defecto.
Por ejemplo, para deshabilitar la barra de herramientas en un proyecto de Astro específico:
*Ventana de terminal*

```shell
astro preferences disable devToolbar
```

Para deshabilitar la barra de herramientas en todos los proyectos de Astro en tu máquina actual:
*Ventana de terminal*

```shell
astro preferences disable --global devToolbar
```

Se puede volver habilitar la barra de herramientas con:
*Ventana de terminal*

```shell
astro preferences enable devToolbar
```

El comando `reset` resetea la preferencia a su valor por defecto:
*Ventana de terminal*

```shell
astro preferences reset devToolbar
```

## `` astro telemetry `` <a id="astro-telemetry"></a>
[Sección titulada «astro telemetry»](#astro-telemetry)

Establece la configuración de telemetría para el usuario actual de la CLI. La telemetría consiste en datos anónimos que proporcionan al equipo de Astro qué funcionalidades son las más utilizadas. Para más información revisa [telemetría de Astro](https://astro.build/telemetry/).
La telemetría se puede deshabilitar con el comando de CLI:
*Ventana de terminal*

```shell
astro telemetry disable
```

La telemetría se puede  volver a habilitar con:
*Ventana de terminal*

```shell
astro telemetry enable
```

El comando `reset` resetea los datos de telemetría:
*Ventana de terminal*

```shell
astro telemetry reset
```

## `` astro create-key `` <a id="astro-create-key"></a>
[Sección titulada «astro create-key»](#astro-create-key)

Genera una clave para cifrar parámetros que se pasan a las islas de servidor.
*Ventana de terminal*

```shell
astro create-key
```

Configura esta clave `ASTRO_KEY` como variable de entorno (por ejemplo en el archivo `.env`) y la incluyen la configuración de compilación del CI/CD o de tu plataforma de alojamiento cuando necesites [una clave consistente para tus islas de servidor (EN)](/es/guides/server-islands/#reusing-the-encryption-key). Esto es útil en situaciones como despliegues graduales, alojamiento en múltiples regiones o el uso de una red de distribución de contenidos (CDN) que almacene en caché páginas que contengan islas de servidor.
## Subcomandos comunes <a id="subcomandos-comunes"></a>
[Sección titulada «Subcomandos comunes»](#subcomandos-comunes)


	**Agregado en:**
	`astro@7.0.0`
El comando [`` astro dev ``](#astro-dev) y, desde la versión v7.2.0, [`` astro preview ``](#astro-preview) admiten los siguientes subcomandos para gestionar el [servidor en segundo plano](#--background).
### `stop` <a id="stop"></a>
[Sección titulada «stop»](#stop)

Detiene el servidor en segundo plano. Envía `SIGTERM` y espera hasta 5 segundos para que el servidor se detenga sin problemas. Si el proceso sigue ejecutándose después de estos segundos, se escala a `SIGKILL`.
### `status` <a id="status"></a>
[Sección titulada «status»](#status)

Comprueba si hay un servidor en ejecución y muestra su URL, PID, y tiempo de actividad.
### `logs` <a id="logs"></a>
[Sección titulada «logs»](#logs)

Muestra los registros del servidor. Solo funciona cuando el servidor ha sido iniciado con la opción [`--background` flag](#--background), ya que los servidores lanzados en primer plano escriben los registros directamente en el terminal.
#### Opciones <a id="opciones"></a>
[Sección titulada «Opciones»](#opciones)

##### `--follow` (`-f`) <a id="--follow--f"></a>
[Sección titulada «--follow (-f)»](#--follow--f)

Transmite el nuevo contenido del registro a medida que se escribe, de forma similar a `` tail -f ``. Sin esta opción, se muestra el contenido actual del archivo de registro y el comando finaliza.
## Opciones comunes <a id="opciones-comunes"></a>
[Sección titulada «Opciones comunes»](#opciones-comunes)

### `` --root <path> `` <a id="--root-path"></a>
[Sección titulada «--root \<path\>»](#--root-path)

Especifica la ruta al proyecto raíz. Si no se especifica, el directorio actual es establecido como raíz.
El directorio raíz se utiliza para encontrar los archivos de configuración de Astro.
*Ventana de terminal*

```shell
astro --root myRootFolder/myProjectFolder dev
```

### `` --config <path> `` <a id="--config-path"></a>
[Sección titulada «--config \<path\>»](#--config-path)

Especifica la ruta al archivo de configuración del proyecto raíz. El valor predeterminado es `astro.config.mjs`. Utiliza esta opción si empleas un nombre distinto para tu archivo de configuración o si este se encuentra en otra carpeta.
*Ventana de terminal*

```shell
astro --config config/astro.config.mjs dev
```

### `--force` <a id="--force"></a>
[Sección titulada «--force»](#--force)


	**Agregado en:**
	`astro@5.0.0`
Limpia la caché de la capa de contenido, forzando una compilación completa.
### `` --mode <string> `` <a id="--mode-string"></a>
[Sección titulada «--mode \<string\>»](#--mode-string)


	**Agregado en:**
	`astro@5.0.0`
Configura el [`modo` (EN)](/es/reference/programmatic-reference/#astroinlineconfigmode) de configuración en línea para tu proyecto.
### `` --outDir <path> `` <a id="--outdir-path"></a>
[Sección titulada «--outDir \<path\>»](#--outdir-path)


	**Agregado en:**
	`astro@3.3.0`
Configura el [`outDir` (EN)](/es/reference/configuration-reference/#outdir) para el proyecto. Pasar esta opción va a sobreescribir el valor de `outDir` en tu archivo `astro.config.mjs`, si existe.
### `` --site <url> `` <a id="--site-url"></a>
[Sección titulada «--site \<url\>»](#--site-url)

Configura la [`página` (EN)](/es/reference/configuration-reference/#site) para tu proyecto. Pasar esta opción va a sobreescribir el valor de `site` en tu archivo `astro.config.mjs`, si existe.
### `` --base <pathname> `` <a id="--base-pathname"></a>
[Sección titulada «--base \<pathname\>»](#--base-pathname)


	**Agregado en:**
	`astro@1.4.1`
Configura la [`base` (EN)](/es/reference/configuration-reference/#base) para tu proyecto. Pasar esta opción va a sobreescribir el valor de `base` en tu archivo `astro.config.mjs`, si existe.
### `` --port <number> `` <a id="--port-number"></a>
[Sección titulada «--port \<number\>»](#--port-number)

Especifica el puerto en el que se ejecutará el servidor de desarrollo y previsualización. Por defecto `4321`.
### `` --host [dirección host opcional] `` <a id="--host-dirección-host-opcional"></a>
[Sección titulada «--host \[dirección host opcional\]»](#--host-dirección-host-opcional)

Configura qué dirección IP el servidor de desarrollo y previsualización deben escuchar (direcciones IP distintas de localhost). Esto puede ser útil para probar el proyecto en dispositivos locales como el teléfono durante el desarrollo.
- `--host` — escucha en todas las direcciones, incluyendo LAN y direcciones públicas.
- `` --host <dirección personalizada> `` — exponer en una dirección IP en `` <dirección personalizada> ``.

### `--allowed-hosts` <a id="--allowed-hosts"></a>
[Sección titulada «--allowed-hosts»](#--allowed-hosts)


	**Agregado en:**
	`astro@5.4.0`
Especifica los nombres de host a los que Astro tiene permitido responder en los modos `dev` o `preview`. Se puede proporcionar una lista de nombres de host separados por comas, o bien el valor `true` para permitir cualquier nombre de host.
Consulta la funcionalidad de [`allowedHosts` de Vite](https://vite.dev/config/server-options.html#server-allowedhosts) para más información, incluidas las implicaciones de seguridad de permitir nombres de host.
### `--verbose` <a id="--verbose"></a>
[Sección titulada «--verbose»](#--verbose)

Habilita los registros detallados, lo que es útil para depuración de errores.
### `--silent` <a id="--silent"></a>
[Sección titulada «--silent»](#--silent)

Habilita los registros silenciosos, lo que va a ejecutar el servidor sin salida por el terminal.
### `--open` <a id="--open"></a>
[Sección titulada «--open»](#--open)

Abre automáticamente la aplicación en el navegador al iniciar el servidor. Se puede proporcionar una URL completa (por ejemplo, `` --open http://example.com ``) o una ruta (por ejemplo, `` --open /about ``) para especificar la URL que se debe abrir.
### `--background` <a id="--background"></a>
[Sección titulada «--background»](#--background)


	**Agregado en:**
	`astro@7.0.0`
Inicia el servidor de desarrollo o el de previsualización desde la v7.2.0, como un proceso en segundo plano independiente y habilita los [registros en formato JSON](#--json).
Al iniciar el servidor, Astro crea un archivo de bloqueo (`.astro/dev.json` o `.astro/preview.json`) para registrar la URL, el puerto y el PID del servidor. Esto evita que se inicien múltiples instancias del servidor para un mismo proyecto.
Esta opción se aplica automáticamente cuando se detecta un agente de IA en macOS y Linux. En Windows, no se produce la ejecución automática en segundo plano: si se detecta un agente de IA, el servidor permanece en primer plano para que dicho agente pueda gestionar el proceso directamente. En todas las plataformas, también es posible utilizar esta opción de forma manual:
*Ventana de terminal*

```shell
astro dev --background
```

Si ya hay un servidor en ejecución del proyecto, el comando muestra la información de dicho servidor y finaliza sin iniciar uno nuevo. Utiliza la opción `--force` para detener el servidor existente e iniciar uno nuevo.
*Ventana de terminal*

```shell
astro dev --background --force
```
Lee acerca del [Modo en segundo plano para agentes con IA](/es/guides/build-with-ai/#modo-en-segundo-plano) para más información sobre la detección automática de agentes y los endpoints de estado.

### `--json` <a id="--json"></a>
[Sección titulada «--json»](#--json)


	**Agregado en:**
	`astro@7.0.0`
Habilita el [registro en formato JSON (EN)](/es/reference/logger-reference/#loghandlersjson), lo cual resulta útil para obtener una salida legible por máquinas.
### `--ignore-lock` <a id="--ignore-lock"></a>
[Sección titulada «--ignore-lock»](#--ignore-lock)


	**Agregado en:**
	`astro@7.1.0`
Evita que se compruebe la existencia de un archivo de bloqueo y que sea necesario crear uno. Esto permite que un nuevo servidor de desarrollo o desde la versión 7.3.0 uno de previsualización pueda iniciarse junto a otro servidor que ya esté en ejecución, en lugar de provocar un error.
*Ventana de terminal*

```shell
astro dev --ignore-lock --port 4322
```

Los [subcomandos comunes](#subcomandos-comunes) no rastrean el nuevo servidor.
Al combinarse con [`--background`](#--background) o [`--force`](#--force), se genera un error, ya que los dos dependen del archivo de bloqueo.
## Opciones globales <a id="opciones-globales"></a>
[Sección titulada «Opciones globales»](#opciones-globales)

Usa estas opciones para obtener información acerca de la CLI de `astro`
### `--version` <a id="--version"></a>
[Sección titulada «--version»](#--version)

Muestra el número de versión de Astro y se detiene.
### `--help` <a id="--help"></a>
[Sección titulada «--help»](#--help)

Muestra el mensaje de ayuda y se detiene.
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