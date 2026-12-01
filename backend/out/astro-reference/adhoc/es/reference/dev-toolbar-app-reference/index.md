---
title: Dev Toolbar App API | Docs
source_url: https://docs.astro.build/es/reference/dev-toolbar-app-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:58.463633Z'
content_hash: bdd3c89be17a20f306c0faaf930827470dc7d3fadf118da9c7dd8af881483734
breadcrumbs: []
parent: null
order: 8
license: null
source_type: file
extracted_at: '2026-11-30T21:39:58.463633+00:00'
---

# Dev Toolbar App API <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
The Astro Dev Toolbar App API allows you to create [Astro Integrations](/en/reference/integrations-reference/) that add apps to the Astro Dev Toolbar. This allows you to add new features and integrations with third-party services.
![](/houston_chef.webp)
**Receta relacionada:**
[
					Create a dev toolbar app (EN)
				](/en/recipes/making-toolbar-apps/)
## Toolbar app integration setup <a id="toolbar-app-integration-setup"></a>
[Section titled “Toolbar app integration setup”](#toolbar-app-integration-setup)

Integrations can add apps to the dev toolbar in [the `astro:config:setup` hook](/en/reference/integrations-reference/#astroconfigsetup).
*my-integration.js*

```ts
/** * @type {() => import('astro').AstroIntegration} */export default () => ({  name: "my-integration",  hooks: {    "astro:config:setup": ({ addDevToolbarApp }) => {      addDevToolbarApp({        id: "my-app",        name: "My App",        icon: "<svg>...</svg>",        entrypoint: "./my-app.js",      });    },  },});
```

### `addDevToolbarApp()` <a id="adddevtoolbarapp"></a>
[Section titled “addDevToolbarApp()”](#adddevtoolbarapp)

**Type:** `` (entrypoint: DevToolbarAppEntry) => void ``

	**Agregado en:**
	`astro@4.0.0`
	
	

A function available to [the `astro:config:setup` hook](/en/reference/integrations-reference/#astroconfigsetup) that adds dev toolbar apps. It takes an object with the following required properties to define the toolbar app: [`id`](#id), [`name`](#name), and [`entrypoint`](#entrypoint). Optionally, you can also define an [`icon`](#icon) for your app.
### `id` <a id="id"></a>
[Section titled “id”](#id)

**Type:** `string`
A unique identifier for the app. This will be used to uniquely identify the app in hooks and events.
*my-integration.js*

```ts
{  id: 'my-app',  // ...}
```

### `name` <a id="name"></a>
[Section titled “name”](#name)

**Type:** `string`
The name of the app. This will be shown to users whenever the app needs to be referenced using a human-readable name.
*my-integration.js*

```ts
{  // ...  name: 'My App',  // ...}
```

### `icon` <a id="icon"></a>
[Section titled “icon”](#icon)

**Type:** `` Icon | string ``  

**Default**: `"?"`
The icon used to display the app in the toolbar. This can either be an icon from [the icon list](#icons), or a string containing the SVG markup of the icon.
*my-integration.js*

```ts
{  // ...  icon: '<svg>...</svg>', // or, e.g. 'astro:logo'  // ...}
```

### `entrypoint` <a id="entrypoint"></a>
[Section titled “entrypoint”](#entrypoint)

**Type:** `` string | URL ``
The path to the file that exports the dev toolbar app.
*my-integration.js*

```ts
{  // ...  entrypoint: './my-app.js',}
```


	**Agregado en:**
	`astro@5.0.0`
The function also accepts a `URL` as `entrypoint`:
*my-integration.js*

```ts
/** * @type {() => import('astro').AstroIntegration} */export default () => ({  name: "my-integration",  hooks: {    "astro:config:setup": ({ addDevToolbarApp }) => {      addDevToolbarApp({        id: "my-app",        name: "My App",        icon: "<svg>...</svg>",        entrypoint: new URL("./my-app.js", import.meta.url),      });    },  },});
```

## Structure of a Dev Toolbar App <a id="structure-of-a-dev-toolbar-app"></a>
[Section titled “Structure of a Dev Toolbar App”](#structure-of-a-dev-toolbar-app)

A Dev Toolbar App is a `.js` or `.ts` file that default exports an object using the [`defineToolbarApp()` function](#definetoolbarapp) available from the `astro/toolbar` module.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas) {    const text = document.createTextNode('Hello World!');    canvas.appendChild(text);  },  beforeTogglingOff() {    const confirmation = window.confirm('Really exit?');    return confirmation;  }});
```

### `defineToolbarApp()` <a id="definetoolbarapp"></a>
[Section titled “defineToolbarApp()”](#definetoolbarapp)

**Type:** `` (app: DevToolbarApp) => DevToolbarApp ``

	**Agregado en:**
	`astro@4.7.0`
	
	

A function that defines the logic of your toolbar app when it is loaded and toggled off.
This function takes an object with an [`init()`](#init) function that will be called when the dev toolbar app is loaded. It can also take a [`beforeTogglingOff()`](#beforetogglingoff) function that will run when the toolbar app is clicked to toggle off its active status.
### `init()` <a id="init"></a>
[Section titled “init()”](#init)

**Type:** `` (canvas: ShadowRoot, app: ToolbarAppEventTarget, server: ToolbarServerHelpers) => void | Promise<void> ``
Although not required, most apps will use this function to define the core behavior of the app. This function will be called only once when the app is loaded, which will either be when the browser is idle or when the user clicks on the app in the UI, depending on which one comes first.
The function receives three arguments to define your app logic: [`canvas`](#canvas) (to render elements to the screen), [`app`](#app) (to send and receive client-side events from the dev toolbar), and [`server`](#server) (to communicate with the server).
#### `canvas` <a id="canvas"></a>
[Section titled “canvas”](#canvas)

**Type:** `ShadowRoot`
A standard [ShadowRoot](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot) that the app can use to render its UI. Elements can be created and added to the ShadowRoot using the standard DOM APIs.
Every app receives its own dedicated ShadowRoot for rendering its UI. Additionally, the parent element is positioned using `` position: absolute; `` so the app UI will not affect the layout of an Astro page.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas) {    canvas.appendChild(document.createTextNode("Hello World!"));  },});
```

#### `app` <a id="app"></a>
[Section titled “app”](#app)

**Type:** `ToolbarAppEventTarget`

	**Agregado en:**
	`astro@4.7.0`
	
	

A standard [`EventTarget`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) with a few additional [helpers for client-side events](#client-side-events) that can be used to send and receive events from the Dev toolbar.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app) {    app.onToggled(({ state }) => {      const text = document.createTextNode(        `The app is now ${state ? "enabled" : "disabled"}!`,      );      canvas.appendChild(text);    });  },});
```

#### `server` <a id="server"></a>
[Section titled “server”](#server)

**Type:** `ToolbarServerHelpers`

	**Agregado en:**
	`astro@4.7.0`
	
	

An object that can be used to [communicate with the server](#client-server-communication).
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app, server) {    server.send("my-message", { message: "Hello!" });
    server.on("server-message", (data) => {      console.log(data.message);    });  },});
```

### `beforeTogglingOff()` <a id="beforetogglingoff"></a>
[Section titled “beforeTogglingOff()”](#beforetogglingoff)

**Type:** `` (canvas: ShadowRoot) => boolean | Promise<boolean> ``

	**Agregado en:**
	`astro@4.7.0`
	
	

This optional function will be called when the user clicks on the app icon in the UI to toggle off the app. This function can be used, for example, to perform cleanup operations, or to ask the user for confirmation before toggling off the app.
If a falsy value is returned, the toggling off will be cancelled and the app will stay enabled.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  // ...  beforeTogglingOff() {    const confirmation = window.confirm(      "Are you sure you want to disable this app?",    );    return confirmation;  },});
```

#### canvas <a id="canvas-1"></a>
[Section titled “canvas”](#canvas-1)

**Type:** `ShadowRoot`
The ShadowRoot of the app, can be used to render any UI needed before closing. Same as the [`canvas` argument of the `init` function](#canvas).
## Client-side Events <a id="client-side-events"></a>
[Section titled “Client-side Events”](#client-side-events)

In addition to the standard methods of an `EventTarget` ([`addEventListener`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget), [`dispatchEvent`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent), [`removeEventListener`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener)etc.), the [`app`](#app) object also has the following methods:
### `onToggled()` <a id="ontoggled"></a>
[Section titled “onToggled()”](#ontoggled)

**Type:** `` (callback: (options: {state: boolean})) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Registers a callback to be called when the user clicks on the app icon in the UI to toggle the app on or off.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app) {    app.onToggled((options) => {      console.log(`The app is now ${options.state ? "enabled" : "disabled"}!`);    });  },});
```

### `onToolbarPlacementUpdated()` <a id="ontoolbarplacementupdated"></a>
[Section titled “onToolbarPlacementUpdated()”](#ontoolbarplacementupdated)

**Type:** `` (callback: (options: {placement: 'bottom-left' | 'bottom-center' | 'bottom-right'})) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

This event is fired when the user changes the placement of the Dev Toolbar. This can, for example, be used to reposition the app’s UI when the toolbar is moved.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app) {    app.onToolbarPlacementUpdated((options) => {      console.log(`The toolbar is now placed at ${options.placement}!`);    });  },});
```

### `toggleState()` <a id="togglestate"></a>
[Section titled “toggleState()”](#togglestate)

**Type:** `` (options: {state: boolean}) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Changes the state of the app. This can be used to enable or disable the app programmatically, for example, when the user clicks on a button in the app’s UI.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app) {    app.toggleState({ state: false });  },});
```

### `toggleNotification()` <a id="togglenotification"></a>
[Section titled “toggleNotification()”](#togglenotification)

**Type:** `` (options: {state?: boolean, level?: 'error' | 'warning' | 'info'}) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Toggles a notification on the app icon. This can be used to inform the user that the app requires attention, or remove the current notification.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app) {    app.toggleNotification({      state: true,      level: "warning",    });  },});
```

#### `state` <a id="state"></a>
[Section titled “state”](#state)

**Type:** `boolean`
Indicates whether or not the app has a notification for the user. When `true`, the app icon will be highlighted. Conversely, when `false`, the highlight will be removed. If this property is not specified, `true` will be assumed.
#### `level` <a id="level"></a>
[Section titled “level”](#level)

**Type:** `` 'error' | 'warning' | 'info' ``  

**Default:** `'error'`
Indicates the level of the notification. This will be used to determine the color and shape (dark pink circle, gold triangle, or blue square) of the highlight on the app icon. If this property is not specified, `'error'` will be assumed.
## Client-Server Communication <a id="client-server-communication"></a>
[Section titled “Client-Server Communication”](#client-server-communication)

Using [Vite’s methods for client-server communication](https://vite.dev/guide/api-plugin.html#client-server-communication), Dev Toolbar Apps and the server can communicate with each other. In order to facilitate sending and receiving custom messages, helper methods are provided for use both in your toolbar app (on the client) and in your integration (on the server).
### On the client <a id="on-the-client"></a>
[Section titled “On the client”](#on-the-client)

In your app, use the [`server` object on the `init()` hook](#server) to send and receive messages to and from the server.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app, server) {    server.send("my-message", { message: "Hello!" });
    server.on("server-message", (data) => {      console.log(data.message);    });  },});
```

#### `send()` <a id="send"></a>
[Section titled “send()”](#send)

**Type:** `` <T>(event: string, payload: T) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Sends data to the server from logic defined in your toolbar app.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app, server) {    server.send("my-app:my-message", { message: "Hello!" });  },});
```

When sending messages from the client to the server, it is good practice to prefix the event name with the app ID or other namespaces to avoid conflicts with other apps or other integrations that may be listening for messages.
#### `on()` <a id="on"></a>
[Section titled “on()”](#on)

**Type:** `` <T>(event: string, callback: (data: T) => void) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Registers a callback to be called when the server sends a message with the specified event.
*src/my-app.js*

```ts
import { defineToolbarApp } from "astro/toolbar";
export default defineToolbarApp({  init(canvas, app, server) {    server.on("server-message", (data) => {      console.log(data.message);    });  },});
```

### On the server <a id="on-the-server"></a>
[Section titled “On the server”](#on-the-server)

In an integration, such as [the integration that adds your toolbar app](#toolbar-app-integration-setup), use the [`astro:server:setup` hook](/en/reference/integrations-reference/#astroserversetup) to access the `toolbar` object to send and receive messages to and from your apps.
*my-integration.js*

```ts
export default () => ({  name: "my-integration",  hooks: {    "astro:config:setup": ({ addDevToolbarApp }) => {},    "astro:server:setup": ({ toolbar }) => {},  },});
```

#### `send()` <a id="send-1"></a>
[Section titled “send()”](#send-1)

**Type:** `` <T>(event: string, payload: T) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Sends data to the client.
*my-integration.js*

```ts
'astro:server:setup': ({ toolbar }) => {  toolbar.send('server-message', { message: 'Hello!' });},
```

#### `on()` <a id="on-1"></a>
[Section titled “on()”](#on-1)

**Type:** `` <T>(event: string, callback: (data: T) => void) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Registers a callback to be called when the client sends a message with the specified event.
*my-integration.js*

```ts
'astro:server:setup': ({ toolbar }) => {  toolbar.on('my-app:my-message', (data) => {    console.log(data.message);  });},
```

#### `onAppInitialized()` <a id="onappinitialized"></a>
[Section titled “onAppInitialized()”](#onappinitialized)

**Type:** `` (appId: string, callback: () => void) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Registers a callback to be called when the app is initialized.
*my-integration.js*

```ts
'astro:server:setup': ({ toolbar }) => {  toolbar.onAppInitialized('my-app', () => {    console.log('The app is now initialized!');  });},
```

#### `onAppToggled()` <a id="onapptoggled"></a>
[Section titled “onAppToggled()”](#onapptoggled)

**Type:** `` (appId: string, callback: (options: {state: boolean}) => void) => void ``

	**Agregado en:**
	`astro@4.7.0`
	
	

Registers a callback to be called when the user clicks on the app icon in the UI to toggle the app on or off.
*my-integration.js*

```ts
'astro:server:setup': ({ toolbar }) => {  toolbar.onAppToggled('my-app', ({ state }) => {    console.log(`The app is now ${state ? 'enabled' : 'disabled'}!`);  });},
```

## Component Library <a id="component-library"></a>
[Section titled “Component Library”](#component-library)

The Dev Toolbar includes a set of web components that can be used to build apps with a consistent look and feel.
### `astro-dev-toolbar-window` <a id="astro-dev-toolbar-window"></a>
[Section titled “astro-dev-toolbar-window”](#astro-dev-toolbar-window)

Shows a window.
The slot of the component will be used as the content of the window.
```html
<astro-dev-toolbar-window>  <p>My content</p></astro-dev-toolbar-window>
```

When building a window using JavaScript, slotted content must go inside the light DOM of the component.
```js
const myWindow = document.createElement('astro-dev-toolbar-window');const myContent = document.createElement('p');myContent.textContent = 'My content';
// use appendChild directly on `window`, not `myWindow.shadowRoot`myWindow.appendChild(myContent);
```

### `astro-dev-toolbar-button` <a id="astro-dev-toolbar-button"></a>
[Section titled “astro-dev-toolbar-button”](#astro-dev-toolbar-button)

Shows a button.
The slot of the component will be used as the content of the button.
```js
const myButton = document.createElement('astro-dev-toolbar-button');myButton.textContent = 'Click me!';myButton.buttonStyle = "purple";myButton.size = "medium";
myButton.addEventListener('click', () => {  console.log('Clicked!');});
```

#### `size` <a id="size"></a>
[Section titled “size”](#size)

**Type:** `` "small" | "medium" | "large" ``  

**Default:** `"small"`
The size of the button.
#### `button-style` <a id="button-style"></a>
[Section titled “button-style”](#button-style)

**Type:** `` "ghost" | "outline" | "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"purple"`
The style of the button. When using `ghost`, the button itself is invisible and only the content of the button will be shown.
In JavaScript, set this property using the `buttonStyle` property to avoid conflict with the native `style` property.
#### `button-border-radius` <a id="button-border-radius"></a>
[Section titled “button-border-radius”](#button-border-radius)

**Type:** `` "normal" | "rounded" ``  

**Default:** `"normal"`

	**Agregado en:**
	`astro@4.8.0`
	
	

The border radius of the button. When using `rounded`, the button will have rounded corners and uniform padding on all sides.
In JavaScript, set this property using the `buttonBorderRadius` property.
### `astro-dev-toolbar-badge` <a id="astro-dev-toolbar-badge"></a>
[Section titled “astro-dev-toolbar-badge”](#astro-dev-toolbar-badge)

Shows a badge.
The slot of the component will be used as the content of the badge.
```html
<astro-dev-toolbar-badge>My badge</astro-dev-toolbar-badge>
```

#### `size` <a id="size-1"></a>
[Section titled “size”](#size-1)

**Type:** `` "small" | "large" ``  

**Default:** `"small"`
The size of the badge.
#### `badge-style` <a id="badge-style"></a>
[Section titled “badge-style”](#badge-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"purple"`
The style (color) of the badge.
In JavaScript, set this property using the `badgeStyle` property to avoid conflict with the native `style` property.
### `astro-dev-toolbar-card` <a id="astro-dev-toolbar-card"></a>
[Section titled “astro-dev-toolbar-card”](#astro-dev-toolbar-card)

Shows a card. Specify an optional `link` attribute to make the card act like an `<a>` element.
When making a card using JavaScript, a `clickAction` property can be specified to make the card act like a `<button>` element.
The slot of the component will be used as the content of the card.
```html
<astro-dev-toolbar-card icon="astro:logo" link="https://github.com/withastro/astro/issues/new/choose">Report an issue</astro-dev-toolbar-card>
```

#### `card-style` <a id="card-style"></a>
[Section titled “card-style”](#card-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"purple"`
The style of the card. The color is only applied to the border of the card on hover.
In JavaScript, set this property using the `cardStyle`.
### `astro-dev-toolbar-toggle` <a id="astro-dev-toolbar-toggle"></a>
[Section titled “astro-dev-toolbar-toggle”](#astro-dev-toolbar-toggle)

Shows a toggle element, acting as a checkbox. This element internally is a simple wrapper around a native `` <input type="checkbox"> `` element. The checkbox element can be accessed using the `input` property.
```ts
const toggle = document.createElement('astro-dev-toolbar-toggle');
toggle.input.addEventListener('change', (evt) => {  console.log(`The toggle is now ${evt.currentTarget.checked ? 'enabled' : 'disabled'}!`);});
```

#### `toggle-style` <a id="toggle-style"></a>
[Section titled “toggle-style”](#toggle-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"gray"`
The style of the toggle.
In JavaScript, set this property using the `toggleStyle` property.
### `astro-dev-toolbar-radio-checkbox` <a id="astro-dev-toolbar-radio-checkbox"></a>
[Section titled “astro-dev-toolbar-radio-checkbox”](#astro-dev-toolbar-radio-checkbox)


	**Agregado en:**
	`astro@4.8.0`
Shows a radio checkbox. Similar to the `astro-dev-toolbar-toggle` component, this element is a simple wrapper around a native `` <input type="radio"> `` element. The radio element can be accessed using the `input` property.
```ts
const radio = document.createElement('astro-dev-toolbar-radio-checkbox');
radio.input.addEventListener('change', (evt) => {  console.log(`The radio is now ${evt.currentTarget.checked ? 'enabled' : 'disabled'}!`);});
```

#### `radio-style` <a id="radio-style"></a>
[Section titled “radio-style”](#radio-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"purple"`
The style of the radio.
In JavaScript, set this property using the `radioStyle` property.
### `astro-dev-toolbar-highlight` <a id="astro-dev-toolbar-highlight"></a>
[Section titled “astro-dev-toolbar-highlight”](#astro-dev-toolbar-highlight)

Can be used to highlight an element on the page. In most cases, you’ll want to position and resize this element using the `top`, `left`, `width` and `height` CSS properties to match the element you want to highlight.
```html
<!-- Highlight the entire page --><astro-dev-toolbar-highlight style="top: 0; left: 0; width: 100%; height: 100%;"></astro-dev-toolbar-highlight>
```

```ts
const elementToHighlight = document.querySelector('h1');const rect = elementToHighlight.getBoundingClientRect();
const highlight = document.createElement('astro-dev-toolbar-highlight');
highlight.style.top = `${Math.max(rect.top + window.scrollY - 10, 0)}px`;highlight.style.left = `${Math.max(rect.left + window.scrollX - 10, 0)}px`;highlight.style.width = `${rect.width + 15}px`;highlight.style.height = `${rect.height + 15}px`;highlight.icon = 'astro:logo';
```

#### `highlight-style` <a id="highlight-style"></a>
[Section titled “highlight-style”](#highlight-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"purple"`
The style of the highlight.
#### `icon` <a id="icon-1"></a>
[Section titled “icon”](#icon-1)

An [icon](#icons) to show in the top right corner of the highlight.
### `astro-dev-toolbar-tooltip` <a id="astro-dev-toolbar-tooltip"></a>
[Section titled “astro-dev-toolbar-tooltip”](#astro-dev-toolbar-tooltip)

Shows a tooltip with different sections. This component is set to `` display: none; `` by default and can be made visible using a `data-show="true"` attribute.
Sections are defined using the `sections` property. This property is an array of objects with the following shape:
```ts
{  title?: string; // Title of the section  inlineTitle?: string; // Title of the section, shown inline next to the title  icon?: Icon; // Icon of the section  content?: string; // Content of the section  clickAction?: () => void | Promise<void>; // Action to perform when clicking on the section  clickDescription?: string; // Description of the action to perform when clicking on the section}
```

```ts
const tooltip = document.createElement('astro-dev-toolbar-tooltip');
tooltip.sections = [{  title: 'My section',  icon: 'astro:logo',  content: 'My content',  clickAction: () => {    console.log('Clicked!')  },  clickDescription: 'Click me!'}]
```

This component is often combined with the `astro-dev-toolbar-highlight` component to show a tooltip when hovering a highlighted element:
```ts
const highlight = document.createElement('astro-dev-toolbar-highlight');
// Position the highlight...
const tooltip = document.createElement('astro-dev-toolbar-tooltip');
// Add sections to the tooltip...
highlight.addEventListener('mouseover', () => {  tooltip.dataset.show = 'true';});
highlight.addEventListener('mouseout', () => {  tooltip.dataset.show = 'false';});
```

### `astro-dev-toolbar-icon` <a id="astro-dev-toolbar-icon"></a>
[Section titled “astro-dev-toolbar-icon”](#astro-dev-toolbar-icon)

Shows an icon. An icon from [the icon list](#icons) can be specified using the `icon` attribute, or the SVG markup of an icon can be passed as a slot.
```html
<astro-dev-toolbar-icon icon="astro:logo" />
```

```html
<astro-dev-toolbar-icon>  <svg>...</svg></astro-dev-toolbar-icon>
```

### `astro-dev-toolbar-select` <a id="astro-dev-toolbar-select"></a>
[Section titled “astro-dev-toolbar-select”](#astro-dev-toolbar-select)


	**Agregado en:**
	`astro@4.6.0`
Shows a select element. Similar to the `astro-dev-toolbar-toggle` component, this element is a simple wrapper around a native `<select>` element. Use the `element` property to have access to the select element.
```ts
const mySelect = document.createElement("astro-dev-toolbar-select");const options = [  { label: "First option", value: "first" },  { label: "Second option", value: "second", isDefault: true },];const myOptions = options.map((option) => {  const optionEl = document.createElement("option");  optionEl.textContent = option.label;  optionEl.setAttribute("value", option.value);  optionEl.selected = option.isDefault || false;  return optionEl;});
mySelect.selectStyle = "green";mySelect.append(...myOptions);
mySelect.element.addEventListener("change", (evt) => {  if (evt.currentTarget instanceof HTMLSelectElement) {    console.log(`The select value is now ${evt.currentTarget.value}!`);  }});
```

#### `select-style` <a id="select-style"></a>
[Section titled “select-style”](#select-style)

**Type:** `` "purple" | "gray" | "red" | "green" | "yellow" | "blue" ``  

**Default:** `"gray"`
The style of the select.
In JavaScript, set this property using the `selectStyle` property.
#### Icons <a id="icons"></a>
[Section titled “Icons”](#icons)

Currently, the following icons are available and can be used in any component that accepts an icon:
- `astro:logo`
- `warning`
- `arrow-down`
- `bug`
- `check-circle`
- `gear`
- `lightbulb`
- `file-search`
- `star`
- `checkmark`
- `dots-three`
- `copy`
- `compress`
- `grid`
- `puzzle`
- `approveUser`
- `checkCircle`
- `resizeImage`
- `searchFile`
- `image`
- `robot`
- `sitemap`
- `gauge`
- `person-arms-spread`
- `arrow-left`
- `houston-detective`

All of the above icons have `fill="currentColor"` set by default and will inherit their color from the parent element.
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