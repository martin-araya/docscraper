---
title: Autenticación | Docs
source_url: https://docs.astro.build/es/guides/authentication
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.140819Z'
content_hash: 18cdff71e076c8a5fccde0c84825e56358ec1ab7d72c97c741f80fbc9ad1b815
breadcrumbs: []
parent: null
order: 1
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.140819+00:00'
---

# Autenticación <a id="_top"></a>

La autenticación y la autorización son dos procesos de seguridad que manejan el acceso a tu sitio web o aplicación. La autenticación verifica la identidad de un visitante, mientras que la autorización otorga acceso a áreas y recursos protegidos.
La autenticación te permite personalizar áreas de tu sitio para personas que han iniciado sesión y proporciona la mayor protección para la información personal o privada. Las bibliotecas de autenticación (por ejemplo, [Better Auth](https://better-auth.com/), [Clerk](https://clerk.com)) proporcionan utilidades para múltiples métodos de autenticación, como el inicio de sesión con correo electrónico y los proveedores de OAuth.
Consulta como [agregar autenticación con Supabase](/es/guides/backend/supabase/#agregar-autenticaci%C3%B3n-con-supabase) o [agregar autenticación con Firebase](/es/guides/backend/firebase/#agregando-autenticaci%C3%B3n-con-firebase) o [agregar autenticación con Scalekit (EN)](/es/guides/backend/scalekit/#adding-authentication-with-scalekit) en nuestras guías dedicadas para estos servicios de backend.
## Better Auth <a id="better-auth"></a>
[Sección titulada «Better Auth»](#better-auth)

Better Auth es un framework agnóstico de autenticación (y autorización) independiente para TypeScript. Proporciona un conjunto completo de funciones listas para usar e incluye un ecosistema de complementos que simplifica la adición de funcionalidades avanzadas.
Es compatible con Astro desde el primer momento, y puedes utilizarlo para añadir autenticación a tu proyecto de Astro.
### Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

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
npm install better-auth
```

*Ventana de terminal*

```shell
pnpm add better-auth
```

*Ventana de terminal*

```shell
yarn add better-auth
```

Para obtener instrucciones detalladas sobre la configuración, consulta la [Guía de instalación de Better Auth](https://www.better-auth.com/docs/installation).
### Configuración <a id="configuración"></a>
[Sección titulada «Configuración»](#configuración)

Configura tu tabla de base de datos para almacenar los datos de los usuarios y tus métodos de autenticación preferidos tal y como se describe en la [Guía de instalación de Better Auth](https://www.better-auth.com/docs/installation#configure-database). A continuación, tendrás que montar el controlador Better Auth en tu proyecto de Astro.
*src/pages/api/auth/\[...all\].ts*

```ts
import { auth } from "../../../lib/auth"; // importa tu instancia de Better Authimport type { APIRoute } from "astro";
export const prerender = false; // Innecesario en modo 'server'
export const ALL: APIRoute = async (ctx) => {  return auth.handler(ctx.request);};
```

Sigue la [Guía de Better Auth en Astro](https://www.better-auth.com/docs/integrations/astro) para obtener más información.
### Uso <a id="uso"></a>
[Sección titulada «Uso»](#uso)

Better Auth ofrece un helper `createAuthClient()` para varios frameworks, incluidos Vanilla JS, React, Vue, Svelte y Solid.
Por ejemplo, para crear un cliente para React, importa el helper desde `'better-auth/react'`:
- 
							[
								
								React
							](#tab-panel-1-0)
						
- 
							[
								
								Solid
							](#tab-panel-1-1)
						
- 
							[
								
								Svelte
							](#tab-panel-1-2)
						
- 
							[
								
								Vue
							](#tab-panel-1-3)
						

*src/lib/auth-client.ts*

```ts
import { createAuthClient } from 'better-auth/react';
export const authClient = createAuthClient();
export const { signIn, signOut } = authClient;
```

*src/lib/auth-client.ts*

```ts
import { createAuthClient } from 'better-auth/solid';
export const authClient = createAuthClient();
export const { signIn, signOut } = authClient;
```

*src/lib/auth-client.ts*

```ts
import { createAuthClient } from 'better-auth/svelte';
export const authClient = createAuthClient();
export const { signIn, signOut } = authClient;
```

*src/lib/auth-client.ts*

```ts
import { createAuthClient } from 'better-auth/vue';
export const authClient = createAuthClient();
export const { signIn, signOut } = authClient;
```

Una vez configurado el cliente, puedes utilizarlo para autenticar usuarios en tus componentes de Astro o en cualquier archivo específico del framework. El siguiente ejemplo añade la posibilidad de iniciar o cerrar sesión con las funciones `signIn()` y `signOut()` configuradas.
*src/pages/index.astro*

```text
---import Layout from "../layouts/Base.astro";---
<Layout>  <button id="login">Login</button>  <button id="logout">Logout</button>
  <script>    const { signIn, signOut } = await import("../lib/auth-client");    const loginButton = document.querySelector<HTMLButtonElement>("#login");    const logoutButton = document.querySelector<HTMLButtonElement>("#logout");
    if (!loginButton || !logoutButton) throw new Error("Buttons not found");
    loginButton.onclick = () =>      signIn.social({        provider: "github",        callbackURL: "/dashboard",      });    logoutButton.onclick = () => signOut();  </script></Layout>
```

A continuación, puedes utilizar el objeto `auth` para obtener los datos de sesión del usuario en tu código del lado del servidor. El siguiente ejemplo personaliza el contenido de la página mostrando el nombre de un usuario autenticado:
*src/pages/index.astro*

```text
---import { auth } from "../lib/auth"; // importa tu instancia de Better Auth
export const prerender = false; // Innecesario en modo 'server'
const session = await auth.api.getSession({  headers: Astro.request.headers,});---
<p>{session.user?.name}</p>
```

También puedes utilizar el objeto `auth` para proteger tus rutas. El siguiente ejemplo utiliza [el enrutamiento avanzado de Astro](/es/guides/routing/#enrutamiento-avanzado) con [Hono](https://hono.dev/) para requerir una sesión autenticada en todas las rutas bajo `/dashboard`, redirigiendo a la página de inicio en caso contrario:
*src/fetch.ts*

```ts
import { Hono, type Context, type Next } from "hono";import { astro } from "astro/hono";import { auth } from "./lib/auth"; // importa tu instancia de Better Auth
const app = new Hono();
// Protege todas las rutas bajo /dashboard.app.use("/dashboard", requireAuth);app.use("/dashboard/*", requireAuth);
// Ejecuta el pipeline integrado de Astro para todas las demás solicitudes.app.use(astro());
export default app;
async function requireAuth(c: Context, next: Next) {  const session = await auth.api.getSession({    headers: c.req.raw.headers,  });  if (!session) {    return c.redirect("/");  }  return next();}
```

### Siguientes pasos <a id="siguientes-pasos"></a>
[Sección titulada «Siguientes pasos»](#siguientes-pasos)

- [Guía de Better Auth en Astro](https://www.better-auth.com/docs/integrations/astro)
- [Ejemplo de Better Auth en Astro](https://github.com/better-auth/examples/tree/main/astro-example)
- [Documentación de Better Auth](https://www.better-auth.com/docs)
- [Repositorio de GitHub de Better Auth](https://github.com/better-auth/better-auth)

## Clerk <a id="clerk"></a>
[Sección titulada «Clerk»](#clerk)

Clerk es una suite completa de UIs incrustables, APIs flexibles y paneles de administración para autenticar y gestionar a tus usuarios. Un [SDK oficial de Clerk para Astro](https://clerk.com/docs/references/astro/overview) está disponible.
### Instalación <a id="instalación-1"></a>
[Sección titulada «Instalación»](#instalación-1)

Instala `@clerk/astro` usando el gestor de paquetes de tu elección.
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
npm install @clerk/astro
```

*Ventana de terminal*

```shell
pnpm add @clerk/astro
```

*Ventana de terminal*

```shell
yarn add @clerk/astro
```

### Configuración <a id="configuración-1"></a>
[Sección titulada «Configuración»](#configuración-1)

Sigue la [guía de inicio rápido de Clerk para Astro](https://clerk.com/docs/quickstarts/astro) para configurar la integración de Clerk y el middleware en tu proyecto de Astro.
### Uso <a id="uso-1"></a>
[Sección titulada «Uso»](#uso-1)

Clerk proporciona componentes que te permiten controlar la visibilidad de las páginas basadas en el estado de autenticación de tu usuario. Muestra a los usuarios desconectados un botón de inicio de sesión en lugar del contenido disponible para los usuarios que han iniciado sesión:
*src/pages/index.astro*

```text
---import Layout from "../layouts/Base.astro";import { Show, UserButton, SignInButton } from "@clerk/astro/components";
export const prerender = false; // Innecesario en modo 'server'---
<Layout>  <Show when="signed-in">    <UserButton />  </Show>  <Show when="signed-out">    <SignInButton />  </Show></Layout>
```

Clerk también te permite proteger rutas en el servidor usando middleware:
1. Configura `clerkMiddleware()` como el manejador de `onRequest` en tu middleware:

*src/middleware.ts*

```ts
import { clerkMiddleware } from "@clerk/astro/server";
export const onRequest = clerkMiddleware({  /* opciones */});
```
2. Accede al estado de autenticación en tus páginas y rutas de API con `locals.auth()`. Esto te permite comprobar si un usuario está autenticado y tomar las acciones adecuadas (p. ej. redirigir a la página de inicio de sesión o devolver una respuesta diferente).




	
				
					
							[
								
								Pages
							](#tab-panel-3-0)
						
							[
								
								API routes
							](#tab-panel-3-1)
						
				
			
	
	src/pages/dashboard.astro`` ---const { isAuthenticated, redirectToSignIn } = Astro.locals.auth(); if (!isAuthenticated) return redirectToSignIn();--- <h1>Dashboard</h1> ``

	src/pages/api/data.ts`` import type { APIRoute } from "astro"; export const GET: APIRoute = ({ locals }) => {  const { isAuthenticated, userId } = locals.auth();   if (!isAuthenticated) {    return new Response("Unauthorized", { status: 401 });  }   return Response.json({ userId });}; ``

### Siguientes pasos <a id="siguientes-pasos-1"></a>
[Sección titulada «Siguientes pasos»](#siguientes-pasos-1)

- Leer la [documentación de `clerk/astro` oficial](https://clerk.com/docs/references/astro/overview)
- Empieza usando una plantilla con el [proyecto de inicio rápido de Clerk + Astro](https://github.com/clerk/clerk-astro-quickstart)

## Lucia <a id="lucia"></a>
[Sección titulada «Lucia»](#lucia)

[Lucia](https://lucia-auth.com/) es un recurso para implementar la autenticación basada en sesiones en varios frameworks, incluido Astro.
### Guías <a id="guías"></a>
[Sección titulada «Guías»](#guías)

1. Crea una [API de sesiones básica](https://lucia-auth.com/sessions/basic-api/) con la base de datos que elijas.
2. Añade [cookies de sesión](https://lucia-auth.com/sessions/cookies/astro) utilizando endpoints y middleware.
3. Implementa [GitHub OAuth](https://lucia-auth.com/tutorials/github-oauth/astro) utilizando las API que has implementado.

### Ejemplos <a id="ejemplos"></a>
[Sección titulada «Ejemplos»](#ejemplos)

- [Ejemplo de Github OAuth en Astro](https://github.com/lucia-auth/example-astro-github-oauth)
- [Ejemplo de Google OAuth en Astro](https://github.com/lucia-auth/example-astro-google-oauth)
- [Ejemplo de correo electrónico y contraseña con 2FA en Astro](https://github.com/lucia-auth/example-astro-email-password-2fa)
- [Ejemplo de correo electrónico y contraseña con 2FA y WebAuthn en Astro](https://github.com/lucia-auth/example-astro-email-password-webauthn)

## Scalekit <a id="scalekit"></a>
[Sección titulada «Scalekit»](#scalekit)

[Scalekit](https://scalekit.com/) es una plataforma de autenticación para aplicaciones B2B y de IA. Gestiona el flujo completo de OAuth 2.0 y OIDC, admitiendo métodos como el inicio de sesión social, SSO empresarial y enlaces mágicos. Luego, devuelve los tokens y un perfil de usuario sin requerir una UI de inicio de sesión personalizada.
Un único entorno de Scalekit puede admitir múltiples aplicaciones. Esto te permite autenticarte una vez y compartir la misma sesión en todas tus propiedades (p. ej. `app.yourcompany.com` y `docs.yourcompany.com`).
### Guía <a id="guía"></a>
[Sección titulada «Guía»](#guía)

Sigue la [guía de Scalekit y Astro (EN)](/es/guides/backend/scalekit/) para agregar autenticación a tu proyecto SSR de Astro utilizando el inicio de sesión social, SSO empresarial y más.
### Ejemplos <a id="ejemplos-1"></a>
[Sección titulada «Ejemplos»](#ejemplos-1)

- [Tutorial de un blog en Astro con autenticación de Scalekit (flujo de código de autorización)](https://github.com/scalekit-developers/astro-scalekit-auth-example)

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Usando Microsoft Entra Id EasyAuth con Astro y Azure Static Web App](https://agramont.net/blog/entra-id-easyauth-with-astro/)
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