---
title: Getting started with service workers
source_url: https://angular.dev/ecosystem/service-workers/getting-started
tech: angular
version: adhoc
scraped_at: '2026-11-23T20:42:37.639564Z'
content_hash: 4f42267d4502f861a280956549b300917c59759c2fc34f137a7a92e0515207e7
breadcrumbs: []
parent: null
order: 0
license: null
---

Extended Ecosystem
Service Workers & PWAs

# Getting started with service workers

This document explains how to enable Angular service worker support in projects that you created with the [Angular CLI](tools/cli). It then uses an example to show you a service worker in action, demonstrating loading and basic caching.
## [Adding a service worker to your project](#adding-a-service-worker-to-your-project) <a id="adding-a-service-worker-to-your-project"></a>

To set up the Angular service worker in your project, run the following CLI command:
```text
ng add @angular/pwa
```

The CLI configures your application to use service workers with the following actions:
1. Adds the `@angular/service-worker` package to your project.
2. Enables service worker build support in the CLI.
3. Imports and registers the service worker with the application's root providers.
4. Updates the `index.html` file:

  - Includes a link to add the `manifest.webmanifest` file
  - Adds a meta tag for `theme-color`
5. Installs icon files to support the installed Progressive Web App (PWA).
6. Creates the service worker configuration file called [`ngsw-config.json`](ecosystem/service-workers/config),
which specifies the caching behaviors and other settings.

Now, build the project:
```text
ng build
```

The CLI project is now set up to use the Angular service worker.
## [Service worker in action: a tour](#service-worker-in-action-a-tour) <a id="service-worker-in-action-a-tour"></a>

This section demonstrates a service worker in action,
using an example application. To enable service worker support during local development, use the production configuration with the following command:
```text
ng serve --configuration=production
```

Alternatively, you can use the [`` http-server package ``](https://www.npmjs.com/package/http-server) from
npm, which supports service worker applications. Run it without installation using:
```text
npx http-server -p 8080 -c-1 dist/<project-name>/browser
```

This will serve your application with service worker support at [http://localhost:8080](http://localhost:8080).
### [Initial load](#initial-load) <a id="initial-load"></a>

With the server running on port `8080`, point your browser at `http://localhost:8080`.
Your application should load normally.
**TIP:** When testing Angular service workers, it's a good idea to use an incognito or private window in your browser to ensure the service worker doesn't end up reading from a previous leftover state, which can cause unexpected behavior.
**HELPFUL:** If you are not using HTTPS, the service worker will only be registered when accessing the application on `localhost`.
### [Simulating a network issue](#simulating-a-network-issue) <a id="simulating-a-network-issue"></a>

To simulate a network issue, disable network interaction for your application.
In Chrome:
1. Select **Tools** \> **Developer Tools** (from the Chrome menu located in the top right corner).
2. Go to the **Network tab**.
3. Select **Offline** in the **Throttling** dropdown menu.
![The offline option in the Network tab is selected](assets/images/guide/service-worker/offline-option.png)

Now the application has no access to network interaction.
For applications that do not use the Angular service worker, refreshing now would display Chrome's Internet disconnected page that says "There is no Internet connection".
With the addition of an Angular service worker, the application behavior changes.
On a refresh, the page loads normally.
Look at the Network tab to verify that the service worker is active.
![Requests are marked as from ServiceWorker](assets/images/guide/service-worker/sw-active.png)
**HELPFUL:** Under the "Size" column, the requests state is `(ServiceWorker)`.
This means that the resources are not being loaded from the network.
Instead, they are being loaded from the service worker's cache.
### [What's being cached?](#whats-being-cached) <a id="whats-being-cached"></a>

Notice that all of the files the browser needs to render this application are cached.
The `ngsw-config.json` boilerplate configuration is set up to cache the specific resources used by the CLI:
- `index.html` (and `index.csr.html` for applications with server-side rendering or prerendering)
- `favicon.ico` and `manifest.webmanifest`
- Build artifacts (JS and CSS bundles)
- Images and fonts anywhere in the browser output (by default `./dist/<project-name>/browser/`)

**IMPORTANT:** The generated `ngsw-config.json` includes a limited list of cacheable fonts and images extensions. In some cases, you might want to modify the glob pattern to suit your needs.
### [Making changes to your application](#making-changes-to-your-application) <a id="making-changes-to-your-application"></a>

Now that you've seen how service workers cache your application, the next step is understanding how updates work.
Make a change to the application, and watch the service worker install the update:
1. If you're testing in an incognito window, open a second blank tab.
This keeps the incognito and the cache state alive during your test.
2. Close the application tab, but not the window.
This should also close the Developer Tools.
3. Shut down `http-server` (Ctrl-c).
4. Open `src/app/app.html` for editing.
5. Change the text `` Hello, {{ title() }} `` to `` Bienvenue à {{ title() }}! ``.
6. Build and run the server again:

```text
ng build
npx http-server -p 8080 -c-1 dist/<project-name>/browser
```

### [Updating your application in the browser](#updating-your-application-in-the-browser) <a id="updating-your-application-in-the-browser"></a>

Now look at how the browser and service worker handle the updated application.
1. Open [http://localhost:8080](http://localhost:8080) again in the same window.
What happens?
![It still says Welcome to Service Workers!](assets/images/guide/service-worker/welcome-msg-en.png)What went wrong?
*Nothing, actually!*
The Angular service worker is doing its job and serving the version of the application that it has **installed**, even though there is an update available.
In the interest of speed, the service worker doesn't wait to check for updates before it serves the application that it has cached.
Look at the `http-server` logs to see the service worker requesting `/ngsw.json`.
This is how the service worker checks for updates.

```text
[2023-09-07T00:37:24.372Z]  "GET /ngsw.json?ngsw-cache-bust=0.9365263935102124" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
```
2. Refresh the page.
![The text has changed to say Bienvenue à app!](assets/images/guide/service-worker/welcome-msg-fr.png)The service worker installed the updated version of your application *in the background*, and the next time the page is loaded or reloaded, the service worker switches to the latest version.

## [Service worker configuration](#service-worker-configuration) <a id="service-worker-configuration"></a>

Angular service workers support comprehensive configuration options through the [`SwRegistrationOptions`](/api/service-worker/SwRegistrationOptions) interface, providing fine-grained control over registration behavior, caching, and script execution.
### [Enabling and disabling service workers](#enabling-and-disabling-service-workers) <a id="enabling-and-disabling-service-workers"></a>

The `enabled` option controls whether the service worker will be registered and related services will attempt to communicate with it.
```text
import {ApplicationConfig, isDevMode} from '@angular/core';
import {provideServiceWorker} from '@angular/service-worker';

export const appConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(), // Disable in development, enable in production
    }),
  ],
};
```

### [Cache control with updateViaCache](#cache-control-with-updateviacache) <a id="cache-control-with-updateviacache"></a>

The `updateViaCache` option controls how the browser consults the HTTP cache during service worker updates. This provides fine-grained control over when the browser fetches updated service worker scripts and imported modules.
```text
export const appConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      updateViaCache: 'imports',
    }),
  ],
};
```

The `updateViaCache` option accepts the following values:
- **`'imports'`** - The HTTP cache is consulted for the service worker script's imported scripts, but not for the service worker script itself
- **`'all'`** - The HTTP cache is consulted for both the service worker script and its imported scripts
- **`'none'`** - The HTTP cache is not consulted for the service worker script or its imported scripts

### [ES Module support with type option](#es-module-support-with-type-option) <a id="es-module-support-with-type-option"></a>

The `type` option enables specifying the script type when registering service workers, providing support for ES module features in your service worker scripts.
```text
export const appConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      type: 'module', // Enable ES module features
    }),
  ],
};
```

The `type` option accepts the following values:
- **`'classic'`** (default) - Traditional service worker script execution. ES module features such as `import` and `export` are NOT allowed in the script
- **`'module'`** - Registers the script as an ES module. Allows use of `import`/`export` syntax and module features

### [Registration scope control](#registration-scope-control) <a id="registration-scope-control"></a>

The `scope` option defines the service worker's registration scope, determining what range of URLs it can control.
```text
export const appConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      scope: '/app/', // Service worker will only control URLs under /app/
    }),
  ],
};
```

- Controls which URLs the service worker can intercept and manage
- By default, the scope is the directory containing the service worker script
- Used when calling `ServiceWorkerContainer.register()`

### [Registration strategy configuration](#registration-strategy-configuration) <a id="registration-strategy-configuration"></a>

The `registrationStrategy` option defines when the service worker will be registered with the browser, providing control over the timing of registration.
```text
export const appConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      registrationStrategy: 'registerWhenStable:30000',
    }),
  ],
};
```

Available registration strategies:
- **`'registerWhenStable:timeout'`** (default: `'registerWhenStable:30000'`) - Register as soon as the application stabilizes (no pending micro-/macro-tasks) but no later than the specified timeout in milliseconds
The timeout is required. Without it, `'registerWhenStable'` registers the service worker immediately.
- **`'registerImmediately'`** - Register the service worker immediately
- **`'registerWithDelay:timeout'`** - Register with a delay of the specified timeout in milliseconds

```text
// Register immediately
export const immediateConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      registrationStrategy: 'registerImmediately',
    }),
  ],
};

// Register with a 5-second delay
export const delayedConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      registrationStrategy: 'registerWithDelay:5000',
    }),
  ],
};
```

You can also provide an Observable factory function for custom registration timing:
```text
import {ApplicationConfig, isDevMode} from '@angular/core';
import {provideServiceWorker} from '@angular/service-worker';
import {timer} from 'rxjs';

export const customConfig: ApplicationConfig = {
  providers: [
    provideServiceWorker('ngsw-worker.js', {
      enabled: !isDevMode(),
      registrationStrategy: () => timer(10_000), // Register after 10 seconds
    }),
  ],
};
```

## [More on Angular service workers](#more-on-angular-service-workers) <a id="more-on-angular-service-workers"></a>

You might also be interested in the following: