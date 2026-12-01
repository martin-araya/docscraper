---
title: Astro Logger API | Docs
source_url: https://docs.astro.build/es/reference/logger-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:01.190375Z'
content_hash: e0e9efd31348a23f718d396bf87ac274943bdb55aadd6ef3bde2adc7eda91642
breadcrumbs: []
parent: null
order: 173
license: null
source_type: file
extracted_at: '2026-11-30T21:40:01.190375+00:00'
---

# Astro Logger API <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.

	**Agregado en:**
	`astro@7.0.0`
The Logger API provides greater control over Astro’s logging infrastructure. This allows you to replace the default console output with custom logging implementations and connect to log aggregation services.
This API includes three ready-to-use loggers and allows you to integrate your own loggers and compose them.
## Custom loggers <a id="custom-loggers"></a>
[Section titled “Custom loggers”](#custom-loggers)

If you do not wish to use one of the [built-in loggers](#built-in-loggers), you can build your own.
A custom logger is made of two parts:
- The [logger config](#the-logger-config), which lets Astro know what implementation to use and what config to forward
- The [logger implementation](#the-logger-implementation), which handles the logging logic

When you define a custom logger, you are in charge of all logs, even the ones emitted by Astro.
### The logger config <a id="the-logger-config"></a>
[Section titled “The logger config”](#the-logger-config)

The [`logger` config](/en/reference/configuration-reference/#logger-options) is an object containing a required [`entrypoint`](/en/reference/configuration-reference/#loggerentrypoint) and an optional [`config`](/en/reference/configuration-reference/#loggerconfig).
The following example configures a custom logger exported by the `@org/custom-logger` package and passes it a `level` option:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  logger: {    entrypoint: "@org/custom-logger",    config: {      level: "warn"    }  }});
```

### The logger implementation <a id="the-logger-implementation"></a>
[Section titled “The logger implementation”](#the-logger-implementation)

The logger implementation handles the logging logic. You implement it in your logger module by exporting a default function that takes the [config](#the-logger-config) as a parameter and returns an [`AstroLoggerDestination` object](#astrologgerdestination) with the required `write()` function.
The following example implements a minimal logger that takes the log `level` from its config into account:
*@org/custom-logger/index.js*

```ts
import { matchesLevel } from "astro/logger";
/** * Minimal example of a custom logger implementation. * * @param {Object} [options] - The logger options. * @param {import("astro").AstroLoggerLevel} [options.level] - The minimum level of logs. Defaults to "info". * @returns {import("astro").AstroLoggerDestination} The custom logger destination. */function orgLogger({ level } = { level: "info" }) {  return {    write(message) {      // Use this utility to understand if the message should be printed      if (matchesLevel(message.level, level)) {        // log message somewhere and take the level into consideration      }    },  };}
export default orgLogger;
```

You can now add your own logs during the rendering of a page using [the runtime APIs](/en/reference/api-reference/#logger).
## Log level <a id="log-level"></a>
[Section titled “Log level”](#log-level)

A level is an internal, arbitrary score assigned to each message. When a logger is configured with a certain level, only the messages with a level equal to or higher are printed.
There are three levels, from the highest to the lowest score:
1. `error`
2. `warn`
3. `info`

The following example configures the JSON logger to print only messages that have the `warn` level or higher:
*astro.config.mjs*

```js
import { defineConfig, logHandlers } from 'astro/config';
export default defineConfig({  logger: logHandlers.json({ level: "warn" })});
```

The `astro/logger` package exposes a [`matchesLevel()`](#matcheslevel) helper to check the log level. This can be useful when [building a custom logger](#custom-loggers).
```js
import { matchesLevel } from "astro/logger";
matchesLevel("error", "info");
```

## Built-in loggers <a id="built-in-loggers"></a>
[Section titled “Built-in loggers”](#built-in-loggers)

Astro offers built-in loggers that applications can use.
### `logHandlers.json()` <a id="loghandlersjson"></a>
[Section titled “logHandlers.json()”](#loghandlersjson)

A logger that outputs messages in a JSON format. A log would look like this:
```json
{ "message": "<the message>", "label": "router", "level": "info", "time": "<UNIX timestamp>"  }
```

#### JSON logger options <a id="json-logger-options"></a>
[Section titled “JSON logger options”](#json-logger-options)

**Type:** `` { pretty: boolean; level: AstroLoggerLevel; } ``  

**Default:** `` { pretty: false, level: 'info' } ``

	**Agregado en:**
	`astro@7.0.0`
	
	

The `json` logger accepts the following options:
- `pretty`: when `true`, the JSON log is printed on multiple lines. Defaults to `false`.
- `level`: the [level](#log-level) of logs that should be printed.

*astro.config.mjs*

```js
import { defineConfig, logHandlers } from 'astro/config';
export default defineConfig({  logger: logHandlers.json({ pretty: true })});
```

### `logHandlers.console()` <a id="loghandlersconsole"></a>
[Section titled “logHandlers.console()”](#loghandlersconsole)

A logger that prints messages using the `console` as its destination. Based on the level of the message, it uses different channels:
- `error` messages are printed using `console.error()`.
- `warn` messages are printed using `console.warn()`.
- `info` messages are printed using `console.info()`.

#### Console logger options <a id="console-logger-options"></a>
[Section titled “Console logger options”](#console-logger-options)

**Type:** `` { level: AstroLoggerLevel } ``  

**Default:** `` { level: 'info' } ``

	**Agregado en:**
	`astro@7.0.0`
	
	

The `console` logger accepts the following options:
- `level`: the [level](#log-level) of logs that should be printed.

*astro.config.mjs*

```js
import { defineConfig, logHandlers } from 'astro/config';
export default defineConfig({  logger: logHandlers.console({ level: 'warn' })});
```

### `logHandlers.node()` <a id="loghandlersnode"></a>
[Section titled “logHandlers.node()”](#loghandlersnode)

A logger that prints messages to [`process.stdout`](https://nodejs.org/api/process.html#processstdout) and [`process.stderr`](https://nodejs.org/api/process.html#processstderr). Level `error` messages are printed to `stderr`, while the others are printed to `stdout`.
This is Astro’s default logger.
#### Node logger options <a id="node-logger-options"></a>
[Section titled “Node logger options”](#node-logger-options)

**Type:** `` { level: AstroLoggerLevel } ``  

**Default:** `` { level: 'info' } ``

	**Agregado en:**
	`astro@7.0.0`
	
	

The `node` logger accepts the following options:
- `level`: the [level](#log-level) of logs that should be printed.

*astro.config.mjs*

```js
import { defineConfig, logHandlers } from 'astro/config';
export default defineConfig({  logger: logHandlers.node({ level: 'warn' })});
```

### `logHandlers.compose()` <a id="loghandlerscompose"></a>
[Section titled “logHandlers.compose()”](#loghandlerscompose)

A particular function that allows configuring multiple loggers in an arbitrary order. The same message is broadcast to all loggers.
The following example composes the console logger and JSON logger using the default log level:
*astro.config.mjs*

```js
import { defineConfig, logHandlers } from 'astro/config';
export default defineConfig({  logger: logHandlers.compose(    logHandlers.console(),    logHandlers.json()  )});
```

## Types reference <a id="types-reference"></a>
[Section titled “Types reference”](#types-reference)

The following types can be imported from the `astro` specifier.
### `AstroRuntimeLogger` <a id="astroruntimelogger"></a>
[Section titled “AstroRuntimeLogger”](#astroruntimelogger)

**Type:** `` { info: (message: string) => void; warn: (message: string) => void; error: (message: string) => void; } ``

	**Agregado en:**
	`astro@7.0.8`
	
	

Describes the [`logger` methods available at runtime](/en/reference/api-reference/#logger) for adding additional logs during page rendering.
### `AstroLoggerDestination` <a id="astrologgerdestination"></a>
[Section titled “AstroLoggerDestination”](#astrologgerdestination)

This is the interface that custom loggers must implement.
#### `AstroLoggerDestination.write()` <a id="astrologgerdestinationwrite"></a>
[Section titled “AstroLoggerDestination.write()”](#astrologgerdestinationwrite)

**Type:** `` (message: AstroLoggerMessage) => void ``
A mandatory method called for each log and accepting an [`AstroLoggerMessage`](#astrologgermessage).
#### `AstroLoggerDestination.flush()` <a id="astrologgerdestinationflush"></a>
[Section titled “AstroLoggerDestination.flush()”](#astrologgerdestinationflush)

**Type:** `` () => Promise<void> | void ``
An optional function called at the end of each request. This is useful for advanced loggers that need to flush log messages while keeping the connection to the destination alive.
#### `AstroLoggerDestination.close()` <a id="astrologgerdestinationclose"></a>
[Section titled “AstroLoggerDestination.close()”](#astrologgerdestinationclose)

**Type:** `` () => Promise<void> | void ``
An optional function called before a server is shut down. This function is usually called by adapters such as `@astrojs/node`.
### `AstroLoggerLevel` <a id="astrologgerlevel"></a>
[Section titled “AstroLoggerLevel”](#astrologgerlevel)

**Type:** `` 'debug' |'info' |'warn' | 'error' | 'silent' ``
Specifies the verbosity level of logs:
- `info`, `warn`, and `error`: defines the minimal [log level](#log-level) to print.
- `silent`: this is equivalent to the [`--silent` CLI flag](/en/reference/cli-reference/#--silent) and enables silent logging.
- `debug`: this is equivalent to the [`--debug` CLI flag](/en/reference/cli-reference/#--verbose) and enables verbose logging, including Vite logging.

### `AstroLoggerMessage` <a id="astrologgermessage"></a>
[Section titled “AstroLoggerMessage”](#astrologgermessage)

**Type:** `` { label: string | null; level: AstroLoggerLevel; message: string;	newLine: boolean; } ``
The incoming object from the [`AstroLoggerDestination.write()`](#astrologgerdestinationwrite) function:
- `message`: the message being logged.
- `level`: the level of the message.
- `label`: an arbitrary label assigned to the log message.
- `newLine`: whether this message should add a trailing newline.

## APIs reference <a id="apis-reference"></a>
[Section titled “APIs reference”](#apis-reference)

The following APIs can be imported from the `astro/logger` specifier.
### `matchesLevel()` <a id="matcheslevel"></a>
[Section titled “matchesLevel()”](#matcheslevel)

**Type:** `` matchesLevel(messageLevel: AstroLoggerLevel, configuredLevel: AstroLoggerLevel) => boolean ``
Given two [log levels](#log-level), it returns whether the first level matches the second level.
```js
import { matchesLevel } from "astro/logger";
matchesLevel("error", "info"); // truematchesLevel("info", "error"); // false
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