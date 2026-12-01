---
title: Referencia de la API de Acciones | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-actions
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:11.262443Z'
content_hash: 8b5d9e8f92c57a36af5481bc4c3b49d11312660f044bca69977983fa930ae65b
breadcrumbs: []
parent: null
order: 176
license: null
source_type: file
extracted_at: '2026-11-30T21:40:11.262443+00:00'
---

# Referencia de la API de Acciones <a id="_top"></a>


	**Agregado en:**
	`astro@4.15.0`
Las Acciones te ayudan a construir un backend con tipado seguro que puedes llamar desde código cliente y formularios HTML. Todas las utilidades para definir y llamar a las acciones están disponibles en el módulo `astro:actions`. Para ejemplos e instrucciones de uso, [consulta la guía de Acciones](/es/guides/actions/).
## Importaciones desde `astro:actions` <a id="importaciones-desde-astroactions"></a>
[Sección titulada «Importaciones desde astro:actions»](#importaciones-desde-astroactions)

```js
import {  ACTION_QUERY_PARAMS,  ActionError,  actions,  defineAction,  getActionContext,  getActionPath,  isActionError,  isInputError, } from 'astro:actions';
```

### `defineAction()` <a id="defineaction"></a>
[Sección titulada «defineAction()»](#defineaction)

**Tipo:** `` ({ accept, input, handler }) => ActionClient ``
La utilidad `defineAction()` se usa para definir nuevas acciones desde el archivo `src/actions/index.ts`. Acepta una función [`handler()`](#propiedad-handler) que contiene la lógica del servidor a ejecutar, y una propiedad opcional [`input`](#validador-del-input) para validar los parámetros de entrada en tiempo de ejecución.
*src/actions/index.ts*

```ts
import { defineAction } from 'astro:actions';import { z } from 'astro/zod';
export const server = {  getGreeting: defineAction({    input: z.object({      name: z.string(),    }),    handler: async (input, context) => {      return `Hola, ${input.name}!`    }  })}
```

#### Propiedad `handler()` <a id="propiedad-handler"></a>
[Sección titulada «Propiedad handler()»](#propiedad-handler)

**Tipo:** `` (input: TInputSchema, context: ActionAPIContext) => TOutput | Promise<TOutput> ``
Una función obligatoria que contiene la lógica del servidor que se ejecuta cuando se llama a la acción. Los datos devueltos por el `handler()` se serializan automáticamente y se envían al caller.
El `handler()` recibe como primer argumento la entrada del usuario. Si se establece un validador [`input`](#validador-del-input), la entrada del usuario se validará antes de ser pasada al handler. El segundo argumento es [un subconjunto del objeto `context` de Astro](#actionapicontext).
Los valores devueltos se procesan usando la [biblioteca devalue](https://github.com/Rich-Harris/devalue). Esto soporta valores JSON y las instancias de `Date()`, `Map()`, `Set()` y `URL()`.
#### Validador del `input` <a id="validador-del-input"></a>
[Sección titulada «Validador del input»](#validador-del-input)

**Tipo:** `` ZodType | undefined ``
La propiedad opcional `input` acepta un [validador Zod](/es/reference/modules/astro-zod/#validadores-comunes-de-tipos-de-datos) (por ejemplo, un objeto Zod o una unión discriminada Zod) para validar las entradas del handler en tiempo de ejecución. Si la acción no pasa la validación, se devuelve [un error `BAD_REQUEST`](#actionerror) y el `handler` no se ejecuta.
Si se omite `input`, el `handler` recibirá una entrada de tipo `unknown` para solicitudes JSON y tipo `FormData` para solicitudes de formulario.
#### Propiedad `accept` <a id="propiedad-accept"></a>
[Sección titulada «Propiedad accept»](#propiedad-accept)

**Tipo:** `` "form" | "json" ``  

**Por defecto:** `json`
Define el formato esperado por una acción:
- Usa `form` cuando tu acción acepte `FormData`.
- Usa `json`, por defecto, para todos los demás casos.

Cuando tu acción acepta entradas de formulario, el validador `z.object()` parseará automáticamente los `FormData` a un objeto tipado. Todos los validadores Zod son compatibles para validar tus entradas.
Aprende más sobre [el uso de validadores con entradas de formularios](/es/guides/actions/#uso-de-validadores-con-entradas-de-formulario) en la guía de Acciones, incluyendo ejemplos de uso y manejo especial de entradas.
### `actions` <a id="actions"></a>
[Sección titulada «actions»](#actions)

**Tipo:** `` Record<string, ActionClient> ``
Un objeto que contiene todas tus acciones con el nombre de la acción como clave asociada a una función para llamar a esta acción.
*src/pages/index.astro*

```text
------
<script>import { actions } from 'astro:actions';
async () => {  const { data, error } = await actions.myAction({ /* ... */ });}</script>
```

Para que Astro reconozca esta propiedad, es posible que necesites reiniciar el servidor de desarrollo o [ejecutar el comando `` astro sync ``](/es/reference/cli-reference/#astro-sync) (`` s + enter ``).
### `isInputError()` <a id="isinputerror"></a>
[Sección titulada «isInputError()»](#isinputerror)

**Tipo:** `` (error?: unknown) => boolean ``
La utilidad `isInputError()` se usa para verificar si [un `ActionError`](#actionerror) es un error de validación de entrada. Cuando el validador `input` es un `z.object()`, los errores de entrada incluyen un objeto `fields` con mensajes de error agrupados por nombre.
Consulta la [guía de errores de entrada en formularios](/es/guides/actions/#mostrar-errores-de-validaci%C3%B3n-en-el-formulario) para más información sobre cómo usar `isInputError()`.
### `isActionError()` <a id="isactionerror"></a>
[Sección titulada «isActionError()»](#isactionerror)

**Tipo:** `` (error?: unknown) => boolean ``
La utilidad `isActionError()` se usa para verificar si tu acción lanzó [un `ActionError`](#actionerror) dentro de la [propiedad handler](#propiedad-handler). Esto es útil para precisar el tipo de un error genérico.
*src/pages/index.astro*

```text
------
<script>import { isActionError, actions } from 'astro:actions';
async () => {  const { data, error } = await actions.myAction({ /* ... */ });  if (isActionError(error)) {    // Manejar errores específicos de la acción    console.log(error.code);  }}</script>
```

### `ActionError` <a id="actionerror"></a>
[Sección titulada «ActionError»](#actionerror)

El constructor `ActionError()` se utiliza para crear errores que son lanzados por el `handler` de una acción. Este acepta una propiedad `code` que describe el error ocurrido (por ejemplo: `"UNAUTHORIZED"`), y una propiedad opcional `message` con detalles adicionales.
El siguiente ejemplo crea un nuevo `ActionError` cuando el usuario no ha iniciado sesión:
*src/actions/index.ts*

```ts
import { defineAction, ActionError } from "astro:actions";
export const server = {  getUserOrThrow: defineAction({    accept: 'form',    handler: async (_, { locals }) => {      if (locals.user?.name !== 'florian') {        throw new ActionError({          code: 'UNAUTHORIZED',          message: 'Not logged in',        });      }      return locals.user;    },  }),}
```

También puedes usar `ActionError` para precisar el tipo de error al manejar los resultados de una acción:
*src/pages/index.astro*

```text
------
<script>import { ActionError, actions } from 'astro:actions';
async () => {  const { data, error } = await actions.myAction({ /* ... */ });  if (error instanceof ActionError) {    // Manejar errores específicos de la acción    console.log(error.code);  }}</script>
```

#### `code` <a id="code"></a>
[Sección titulada «code»](#code)

**Tipo:** `ActionErrorCode`
Define una versión legible para humanos de un [código de estado HTTP](#actionerrorcode).
#### `message` <a id="message"></a>
[Sección titulada «message»](#message)

**Tipo:** `string`
La propiedad opcional para describir el error (por ejemplo, “El usuario debe iniciar sesión.”).
#### `stack` <a id="stack"></a>
[Sección titulada «stack»](#stack)

**Tipo:** `string`
Una propiedad opcional para pasar el seguimiento de la pila.
### `getActionContext()` <a id="getactioncontext"></a>
[Sección titulada «getActionContext()»](#getactioncontext)

**Tipo:** `` (context: APIContext) => AstroActionContext ``

	**Agregado en:**
	`astro@5.0.0`
	
	

`getActionContext()` es una función que se llama desde el manejador de tu middleware para obtener información sobre las solicitudes de acciones entrantes. Esta función devuelve un objeto `action` con información sobre la solicitud, un método `deserializeActionResult()`, y las funciones `setActionResult()` y `serializeActionResult()` para establecer programáticamente el valor retornado por `Astro.getActionResult()`.
`getActionContext()` te permite obtener y establecer resultados de acciones de forma programática usando middleware, lo que facilita persistir resultados de acciones provenientes de formularios HTML, restringir solicitudes de acciones con verificaciones de seguridad adicionales, y más.
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';import { getActionContext } from 'astro:actions';
export const onRequest = defineMiddleware(async (context, next) => {  const { action, setActionResult, serializeActionResult } = getActionContext(context);  if (action?.calledFrom === 'form') {    const result = await action.handler();    setActionResult(action.name, serializeActionResult(result));  }  return next();});
```

#### `action` <a id="action"></a>
[Sección titulada «action»](#action)

**Tipo:** `` { calledFrom: “rpc” | “form”; name: string; handler: () => Promise<SafeResult>; } | undefined ``
`action` es un objeto que contiene información sobre una solicitud de acción entrante. Está disponible a través de [`getActionContext()`](#getactioncontext), y proporciona el nombre de la acción, el manejador, y si la acción fue llamada desde una función RPC del lado cliente (por ejemplo, `actions.newsletter()`) o desde una acción de formulario HTML.
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';import { getActionContext } from 'astro:actions';
export const onRequest = defineMiddleware(async (context, next) => {  const { action, setActionResult, serializeActionResult } = getActionContext(context);  if (action?.calledFrom === 'rpc' && action.name.startsWith('private')) {    // Comprobar que el token de sesión sea válido  }  // ...});
```

##### `action.calledFrom` <a id="actioncalledfrom"></a>
[Sección titulada «action.calledFrom»](#actioncalledfrom)

**Tipo:** `` "rpc" | "form" ``
Si una acción fue llamada usando una función RPC o una acción de formulario HTML.
##### `action.name` <a id="actionname"></a>
[Sección titulada «action.name»](#actionname)

**Tipo:** `string`
El nombre de la acción. Útil para rastrear la fuente del resultado de una acción durante una redirección.
##### `action.handler()` <a id="actionhandler"></a>
[Sección titulada «action.handler()»](#actionhandler)

**Tipo:** `` () => Promise<SafeResult> ``
Un método para llamar programáticamente a una acción y obtener el resultado.
#### `setActionResult()` <a id="setactionresult"></a>
[Sección titulada «setActionResult()»](#setactionresult)

**Tipo:** `` (actionName: string, actionResult: SerializedActionResult) => void ``
`setActionResult()` es una función para establecer programáticamente el valor que retorna `Astro.getActionResult()` en middleware. Se le pasa el nombre de la acción y un resultado de acción serializado mediante [`serializeActionResult()`](#serializeactionresult). Llamar a esta función desde el middleware desactivará el manejo del resultado de la acción propio de Astro.
Esto es útil cuando se llaman las acciones desde un formulario HTML para persistir y cargar resultados desde una sesión.
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';import { getActionContext } from 'astro:actions';export const onRequest = defineMiddleware(async (context, next) => {  const { action, setActionResult, serializeActionResult } = getActionContext(context);  if (action?.calledFrom === 'form') {    const result = await action.handler();    // ... manejar el resultado de la acción    setActionResult(action.name, serializeActionResult(result));  }  return next();});
```
Consulta la [guía avanzada de sesiones](/es/guides/actions/#avanzado-persistir-los-resultados-de-una-acci%C3%B3n-con-una-sesi%C3%B3n) para ver una implementación de ejemplo usando Netlify Blob.

#### `serializeActionResult()` <a id="serializeactionresult"></a>
[Sección titulada «serializeActionResult()»](#serializeactionresult)

**Tipo:** `` (res: SafeResult) => SerializedActionResult ``
`serializeActionResult()` serializa el resultado de una acción a JSON para su persistencia. Esto es necesario para manejar correctamente valores de retorno que no son JSON, como `Map` o `Date`, así como el objeto `ActionError`.
Llama a esta función al serializar un resultado de acción para pasarlo a `setActionResult()`:
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';import { getActionContext } from 'astro:actions';
export const onRequest = defineMiddleware(async (context, next) => {  const { action, setActionResult, serializeActionResult } = getActionContext(context);  if (action) {    const result = await action.handler();    setActionResult(action.name, serializeActionResult(result));  }  // ...});
```

#### `deserializeActionResult()` <a id="deserializeactionresult"></a>
[Sección titulada «deserializeActionResult()»](#deserializeactionresult)

**Tipo:** `` (res: SerializedActionResult) => SafeResult ``
`deserializeActionResult()` revierte el efecto de [`serializeActionResult()`](#serializeactionresult) y devuelve un resultado de acción a su estado original. Esto es útil para acceder a los objetos `data` y `error` en un resultado de acción serializado.
### `getActionPath()` <a id="getactionpath"></a>
[Sección titulada «getActionPath()»](#getactionpath)

**Tipo:** `` (action: ActionClient) => string ``

	**Agregado en:**
	`astro@5.1.0`
	
	

La utilidad `getActionPath()` acepta una acción y devuelve una ruta URL para que puedas ejecutar una llamada a la acción como una operación `fetch()` directamente. Esto te permite proporcionar detalles como encabezados personalizados cuando llamas a tu acción. Luego, puedes [manejar los datos devueltos con formato personalizado](/es/guides/actions/#manejo-de-los-datos-retornados) según sea necesario, como si hubieras llamado a una acción directamente.
Este ejemplo muestra cómo llamar a una acción definida como `like` pasando el encabezado `Authorization` y la opción [`keepalive`](https://developer.mozilla.org/en-US/docs/Web/API/Request/keepalive):
*src/components/my-component.astro*

```text
<script>import { actions, getActionPath } from 'astro:actions'
await fetch(getActionPath(actions.like), {  method: 'POST',  headers: {    'Content-Type': 'application/json',    Authorization: 'Bearer YOUR_TOKEN'  },  body: JSON.stringify({ id: 'YOUR_ID' }),  keepalive: true})</script>
```

Este ejemplo muestra cómo llamar a la misma acción `like` utilizando la API [`sendBeacon`](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon):
*src/components/my-component.astro*

```text
<script>import { actions, getActionPath } from 'astro:actions'
navigator.sendBeacon(  getActionPath(actions.like),  new Blob([JSON.stringify({ id: 'YOUR_ID' })], {    type: 'application/json'  }))</script>
```

### `ACTION_QUERY_PARAMS` <a id="action_query_params"></a>
[Sección titulada «ACTION\_QUERY\_PARAMS»](#action_query_params)

**Tipo:** `` { actionName: string, actionPayload: string } ``
Un objeto que contiene los nombres de los parámetros de consulta utilizados internamente por Astro al manejar envíos de acciones de formularios.
Cuando envías un formulario utilizando una acción, se agregan los siguientes parámetros de consulta a la URL para rastrear la llamada a la acción:
- `actionName` - El parámetro de consulta que contiene el nombre de la acción que se está llamando
- `actionPayload` - El parámetro de consulta que contiene los datos del formulario serializados

Esta constante puede ser útil cuando necesitas limpiar las URLs después de enviar un formulario. Por ejemplo, es posible que desees eliminar los parámetros de consulta relacionados con la acción durante una redirección:
*src/pages/api/contact.ts*

```ts
import type { APIRoute } from "astro";import { ACTION_QUERY_PARAMS } from "astro:actions";
export const GET: APIRoute = ({ redirect, request }) => {  const link = new URL(request.url).searchParams;  link.delete(ACTION_QUERY_PARAMS.actionName);  link.delete(ACTION_QUERY_PARAMS.actionPayload);
  return redirect(link.toString(), 303);};
```

## Tipos de `astro:actions` <a id="tipos-de-astroactions"></a>
[Sección titulada «Tipos de astro:actions»](#tipos-de-astroactions)

```ts
import type {  ActionAPIContext,  ActionClient,  ActionErrorCode,  ActionInputSchema,  ActionReturnType,  SafeResult, } from 'astro:actions';
```

### `ActionAPIContext` <a id="actionapicontext"></a>
[Sección titulada «ActionAPIContext»](#actionapicontext)

Un subconjunto del [objeto de contexto de Astro (EN)](/es/reference/api-reference/). Las siguientes propiedades no están disponibles: `callAction`, `getActionResult`, `props` y `redirect`.
### `ActionClient` <a id="actionclient"></a>
[Sección titulada «ActionClient»](#actionclient)

**Tipos:**
- 
`` (input?: any) => Promise<SafeResult> ``

- `` { queryString?: string; orThrow: (input?: any) => Promise<Awaited<TOutput>>; } ``

Representa una acción que se llamará en el cliente. Puedes usarla como una función que acepta datos de entrada y devuelve una Promesa con un [objeto `SafeResult`](#saferesult) que contiene el resultado de la acción o errores de validación.
El siguiente ejemplo muestra cómo puedes proporcionar manejo de errores con una declaración `if` cuando falla el incremento del contador de likes:
*src/pages/posts/post-1.astro*

```text
------
<!-- tu plantilla -->
<script>import { actions } from 'astro:actions';
const post = document.querySelector('article');const button = document.querySelector('button');button?.addEventListener('click', async () => {  const { data: updatedLikes, error } = await actions.likePost({ postId: post?.id });  if (error) {    /* manejar errores */  }})</script>
```

Alternativamente, puedes usarlo como un objeto que te da acceso a la propiedad `queryString` y a un método alternativo `orThrow()`.
#### `ActionClient.queryString` <a id="actionclientquerystring"></a>
[Sección titulada «ActionClient.queryString»](#actionclientquerystring)

**Tipo:** `string`
Una representación en cadena de la acción que se puede utilizar para construir URLs de acciones de formularios. Esto puede ser útil cuando tu componente de formulario se usa en varios lugares pero necesitas redirigir a una URL diferente al enviar.
El siguiente ejemplo utiliza `queryString` para construir una URL que se pasará al atributo `action` del formulario a través de una prop personalizada:
*src/pages/postal-service.astro*

```text
---import { actions } from 'astro:actions';import FeedbackForm from "../components/FeedbackForm.astro";
const feedbackUrl = new URL('/feedback', Astro.url);feedbackUrl.search = actions.myAction.queryString;---<FeedbackForm sendTo={feedbackUrl.pathname} />
```

#### `ActionClient.orThrow()` <a id="actionclientorthrow"></a>
[Sección titulada «ActionClient.orThrow()»](#actionclientorthrow)

**Tipo:** `` (input?: any) => Promise<Awaited<TOutput>> ``
Un método que lanza un error al fallar en lugar de devolver los errores. Esto es útil cuando prefieres excepciones en lugar del manejo tradicional de errores.
El siguiente ejemplo utiliza `orThrow()` para omitir el manejo de errores cuando falla el incremento del contador de likes:
*src/pages/posts/post-1.astro*

```text
------
<!-- tu plantilla -->
<script>import { actions } from 'astro:actions';
const post = document.querySelector('article');const button = document.querySelector('button');button?.addEventListener('click', async () => {  const updatedLikes = await actions.likePost.orThrow({ postId: post?.id });})</script>
```

### `ActionErrorCode` <a id="actionerrorcode"></a>
[Sección titulada «ActionErrorCode»](#actionerrorcode)

**Tipo:** `string`
Un tipo de unión de códigos de estado HTTP estándar [definidos por la IANA](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml) utilizando las versiones legibles para humanos como cadenas en mayúsculas separadas por un guion bajo (por ejemplo, `BAD_REQUEST` o `PAYLOAD_TOO_LARGE`).
### `ActionInputSchema` <a id="actioninputschema"></a>
[Sección titulada «ActionInputSchema»](#actioninputschema)

**Tipo:** `ZodType`

	**Agregado en:**
	`astro@5.16.0`
	
	

Un tipo de utilidad que infiere automáticamente el tipo de TypeScript de la entrada de una acción basado en su esquema Zod. Esto puede ser útil para hacer referencia al [tipo de validador `input`](#validador-del-input) de una acción como un objeto en tus propias definiciones de tipos.
Devuelve `never` cuando se omite el [validador `input`](#validador-del-input).
El siguiente ejemplo utiliza `ActionInputSchema` en una acción llamada `contact` para:
- Obtener el tipo de esquema Zod para la entrada de la acción.
- Obtener el tipo de entrada esperado del validador de la acción.

*src/components/Form.astro*

```text
---import { actions, type ActionInputSchema } from "astro:actions";import { z } from "astro/zod";
type ContactSchema = ActionInputSchema<typeof actions.contact>;type ContactInput = z.input<ContactSchema>;---
```

### `ActionReturnType` <a id="actionreturntype"></a>
[Sección titulada «ActionReturnType»](#actionreturntype)

**Tipo:** `Awaited<ReturnType<ActionHandler>>`
Un tipo de utilidad que extrae el tipo de salida de [un manejador de acción](#defineaction). Esto desenvuelve tanto la `Promise` (si el manejador es asíncrono) como el `ReturnType` para darte el [tipo de salida real](#saferesult). Esto puede ser útil si necesitas hacer referencia al tipo de salida de una acción en tus propias definiciones de tipos.
El siguiente ejemplo utiliza `ActionReturnType` para obtener el tipo de salida esperado para una acción llamada `contact`:
*src/components/Form.astro*

```text
---import { actions, type ActionReturnType } from "astro:actions";
type ContactResult = ActionReturnType<typeof actions.contact>;---
```

### `SafeResult` <a id="saferesult"></a>
[Sección titulada «SafeResult»](#saferesult)

**Tipo:** `` { data: TOutput, error: undefined } | { data: undefined, error: ActionError } ``
Representa el resultado de una llamada a una acción:
- en caso de éxito, `data` contiene la salida de la acción y `error` es `undefined`.
- en caso de fallo, `error` contiene un [`ActionError`](#actionerror) con errores de validación o errores en tiempo de ejecución, y `data` es `undefined`.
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