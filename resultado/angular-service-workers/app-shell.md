---
title: App shell pattern
source_url: https://angular.dev/ecosystem/service-workers/app-shell
tech: angular
version: adhoc
scraped_at: '2026-11-23T20:42:37.642389Z'
content_hash: 61d98377ff4cccc29cc337934c2655a9144e25b7a7600e551d78c58b7a10dd4d
breadcrumbs: []
parent: null
order: 0
license: null
---

Extended Ecosystem
Service Workers & PWAs

# App shell pattern

The [App shell pattern](https://developer.chrome.com/blog/app-shell) is a way to render a portion of your application using a route at build time.
It can improve the user experience by quickly launching a static rendered page (a skeleton common to all pages) while the browser downloads the full client version and switches to it automatically after the code loads.
This gives users a meaningful first paint of your application that appears quickly because the browser can render the HTML and CSS without the need to initialize any JavaScript.
1. [Prepare the application](#prepare-the-application)
  
  
      Do this with the following Angular CLI command:
For an existing application, you have to manually add the [`Router`](/api/router/Router) and defining a `<router-outlet>` within your application.

```text
ng new my-app
```
2. [Create the application shell](#create-the-application-shell)
  
  
      Use the Angular CLI to automatically create the application shell.
For more information about this command, see [App shell command](cli/generate/app-shell).
The command updates the application code and adds extra files to the project structure.

```text
ng generate app-shell
```

```text
src
├── app
│ ├── app.config.server.ts # server application configuration
│ ├── app.routes.server.ts # server routes configuration
│ └── app-shell # app-shell component
│   ├── app-shell.css
│   ├── app-shell.html
│   ├── app-shell.spec.ts
│   └── app-shell.ts
└── main.server.ts # main server application bootstrapping
```
3. [Verify the application is built with the shell content](#verify-the-application-is-built-with-the-shell-content)
  
  
      Or to use the production configuration.
To verify the build output, open `dist/my-app/browser/index.html`.
Look for default text `` app-shell works! `` to show that the application shell route was rendered as part of the output.

```text
ng build --configuration=development
```

```text
ng build
```