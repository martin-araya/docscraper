---
title: Firebase y Astro | Docs
source_url: https://docs.astro.build/es/guides/backend/firebase
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.662129Z'
content_hash: fe604dfbc6ec56f8413066cbb20015f695f438263c214fdfe50758654bc35146
breadcrumbs: []
parent: null
order: 5
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.662129+00:00'
---

# Firebase y Astro <a id="_top"></a>

[Firebase](https://firebase.google.com/) es una plataforma de desarrollo de aplicaciones que proporciona una base de datos NoSQL, autenticación, suscripciones en tiempo real, funciones y almacenamiento.
Consulta nuestra guía independiente para [desplegar en Firebase Hosting](/es/guides/deploy/firebase/).
## Inicializando Firebase en Astro <a id="inicializando-firebase-en-astro"></a>
[Sección titulada «Inicializando Firebase en Astro»](#inicializando-firebase-en-astro)

### Prerrequesitos <a id="prerrequesitos"></a>
[Sección titulada «Prerrequesitos»](#prerrequesitos)

- Un [proyecto de Firebase con una aplicación web configurada](https://firebase.google.com/docs/web/setup).
- Un proyecto de Astro con [`` output: 'server' `` para renderizado bajo demanda](/es/guides/on-demand-rendering/) habilitado.
- Credenciales de Firebase: Necesitarás dos conjuntos de credenciales para conectar Astro a Firebase:

  - Credenciales de la aplicación web: Estas credenciales serán utilizadas por el lado del cliente de tu aplicación. Puedes encontrarlas en la consola de Firebase en *Project settings \> General*. Desplázate hacia abajo hasta la sección **Your apps** y haz clic en el icono de **Web app**.
  - Credenciales del proyecto: Estas credenciales serán utilizadas por el lado del servidor de tu aplicación. Puedes generarlas en la consola de Firebase en *Project settings \> Service accounts \> Firebase Admin SDK \> Generate new private key*.

### Agregando credenciales de Firebase <a id="agregando-credenciales-de-firebase"></a>
[Sección titulada «Agregando credenciales de Firebase»](#agregando-credenciales-de-firebase)

Para agregar tus credenciales de Firebase a Astro, crea un archivo `.env` en la raíz de tu proyecto con las siguientes variables:
*.env*

```ini
FIREBASE_PRIVATE_KEY_ID=TU_ID_DE_LLAVE_PRIVADAFIREBASE_PRIVATE_KEY=TU_LLAVE_PRIVADAFIREBASE_PROJECT_ID=TU_ID_DE_PROYECTOFIREBASE_CLIENT_EMAIL=TU_EMAIL_CLIENTEFIREBASE_CLIENT_ID=TU_ID_CLIENTEFIREBASE_AUTH_URI=TU_AUTH_URIFIREBASE_TOKEN_URI=TU_TOKEN_URIFIREBASE_AUTH_CERT_URL=TU_AUTH_CERT_URLFIREBASE_CLIENT_CERT_URL=TU_CLIENT_CERT_URL
```

Ahora, estas variables de entorno están disponibles para su uso en tu proyecto.
Si deseas tener IntelliSense para tus variables de entorno de Firebase, edita o crea el archivo `env.d.ts` en tu directorio `src/` y configura tus tipos:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly FIREBASE_PRIVATE_KEY_ID: string;  readonly FIREBASE_PRIVATE_KEY: string;  readonly FIREBASE_PROJECT_ID: string;  readonly FIREBASE_CLIENT_EMAIL: string;  readonly FIREBASE_CLIENT_ID: string;  readonly FIREBASE_AUTH_URI: string;  readonly FIREBASE_TOKEN_URI: string;  readonly FIREBASE_AUTH_CERT_URL: string  readonly FIREBASE_CLIENT_CERT_URL: string;}
interface ImportMeta {  readonly env: ImportMetaEnv;}
```

Tu proyecto ahora debería incluir estos nuevos archivos:
- 

> **Directoriosrc/**

  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json

### Instalando dependencias <a id="instalando-dependencias"></a>
[Sección titulada «Instalando dependencias»](#instalando-dependencias)

Para conectar Astro con Firebase, instala los siguientes paquetes utilizando el comando único correspondiente a tu gestor de paquetes preferido:
- `firebase` - el SDK de Firebase para el lado del cliente
- `firebase-admin` - el SDK de Firebase Admin para el lado del servidor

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
npm install firebase firebase-admin
```

*Ventana de terminal*

```shell
pnpm add firebase firebase-admin
```

*Ventana de terminal*

```shell
yarn add firebase firebase-admin
```

A continuación, crea una carpeta llamada `firebase` en el directorio `src/` y agrega dos archivos nuevos a esta carpeta: `client.ts` y `server.ts`.
En `client.ts`, agrega el siguiente código para inicializar Firebase en el cliente utilizando las credenciales de tu aplicación web y el paquete `firebase`:
*src/firebase/client.ts*

```ts
import { initializeApp } from "firebase/app";
const firebaseConfig = {  apiKey: "mi-clave-publica-de-la-api",  authDomain: "mi-dominio-autentificado",  projectId: "el-id-de-mi-proyecto",  storageBucket: "mi-bucket-de-almacenamiento",  messagingSenderId: "el-id-de-mi-emisor",  appId: "el-id-de-mi-app",};
export const app = initializeApp(firebaseConfig);
```

En `server.ts`, agrega el siguiente código para inicializar Firebase en el servidor utilizando las credenciales de tu proyecto y el paquete `firebase-admin`:
*src/firebase/server.ts*

```ts
import type { ServiceAccount } from "firebase-admin";import { initializeApp, cert, getApps } from "firebase-admin/app";
const activeApps = getApps();const serviceAccount = {  type: "service_account",  project_id: import.meta.env.FIREBASE_PROJECT_ID,  private_key_id: import.meta.env.FIREBASE_PRIVATE_KEY_ID,  private_key: import.meta.env.FIREBASE_PRIVATE_KEY,  client_email: import.meta.env.FIREBASE_CLIENT_EMAIL,  client_id: import.meta.env.FIREBASE_CLIENT_ID,  auth_uri: import.meta.env.FIREBASE_AUTH_URI,  token_uri: import.meta.env.FIREBASE_TOKEN_URI,  auth_provider_x509_cert_url: import.meta.env.FIREBASE_AUTH_CERT_URL,  client_x509_cert_url: import.meta.env.FIREBASE_CLIENT_CERT_URL,};
const initApp = () => {  if (import.meta.env.PROD) {    console.info('PROD env detected. Using default service account.')    // Usa la configuración predeterminada en las funciones de Firebase. Debería estar ya inyectada en el servidor por Firebase.    return initializeApp()  }  console.info('Loading service account from env.')  return initializeApp({    credential: cert(serviceAccount as ServiceAccount)  })}
export const app = activeApps.length === 0 ? initApp() : activeApps[0];
```

Finalmente, tu proyecto ahora debería incluir estos nuevos archivos:
- 

> **Directoriosrc**

  - env.d.ts
  - 

> **Directoriofirebase**

    - **client.ts**
    - **server.ts**
- .env
- astro.config.mjs
- package.json

## Agregando autenticación con Firebase <a id="agregando-autenticación-con-firebase"></a>
[Sección titulada «Agregando autenticación con Firebase»](#agregando-autenticación-con-firebase)

### Prerrequesitos <a id="prerrequesitos-1"></a>
[Sección titulada «Prerrequesitos»](#prerrequesitos-1)

- Un proyecto de Astro [inicializado con Firebase](#inicializando-firebase-en-astro).
- Un proyecto de Firebase con autenticación por correo electrónico/contraseña habilitada en la consola de Firebase bajo la método *Authentication \> Sign-in*.

### Creando endpoints del servidor de autenticación <a id="creando-endpoints-del-servidor-de-autenticación"></a>
[Sección titulada «Creando endpoints del servidor de autenticación»](#creando-endpoints-del-servidor-de-autenticación)

La autenticación de Firebase en Astro requiere los siguientes tres [endpoints del servidor de Astro (EN)](/es/guides/endpoints/):
- `` GET /api/auth/signin `` - para iniciar sesión a un usuario
- `` GET /api/auth/signout `` - para cerrar la sesión a un usuario
- `` POST /api/auth/register `` - para registrar un usuario

Crea tres endpoints relacionados con la autenticación en un nuevo directorio `src/pages/api/auth/`: `signin.ts`, `signout.ts` y `register.ts`.
`signin.ts` contiene el código para iniciar sesión de un usuario utilizando Firebase:
*src/pages/api/auth/signin.ts*

```ts
import type { APIRoute } from "astro";import { app } from "../../../firebase/server";import { getAuth } from "firebase-admin/auth";
export const GET: APIRoute = async ({ request, cookies, redirect }) => {  const auth = getAuth(app);
  /* Obtener el token de las cabeceras de la solicitud */  const idToken = request.headers.get("Authorization")?.split("Bearer ")[1];  if (!idToken) {    return new Response(      "Token no encontrado",      { status: 401 }    );  }
  /* Verificar la id del token */  try {    await auth.verifyIdToken(idToken);  } catch (error) {    return new Response(      "Token invalido",      { status: 401 }    );  }
  /* Crear y establecer una cookie de sesión */  const fiveDays = 60 * 60 * 24 * 5 * 1000;  const sessionCookie = await auth.createSessionCookie(idToken, {    expiresIn: fiveDays,  });
  cookies.set("__session", sessionCookie, {    path: "/",    maxAge: fiveDays / 1000,  });
  return redirect("/dashboard");};
```

`signout.ts` contiene el código para cerrar la sesión de un usuario eliminando la cookie de sesión:
*src/pages/api/auth/signout.ts*

```ts
import type { APIRoute } from "astro";
export const GET: APIRoute = async ({ redirect, cookies }) => {  cookies.delete("__session", {    path: "/",  });  return redirect("/signin");};
```

`register.ts` contiene el código para registrar un usuario utilizando Firebase:
*src/pages/api/auth/register.ts*

```ts
import type { APIRoute } from "astro";import { getAuth } from "firebase-admin/auth";import { app } from "../../../firebase/server";
export const POST: APIRoute = async ({ request, redirect }) => {  const auth = getAuth(app);
  /* Obtener los datos del formulario */  const formData = await request.formData();  const email = formData.get("email")?.toString();  const password = formData.get("password")?.toString();  const name = formData.get("name")?.toString();
  if (!email || !password || !name) {    return new Response(      "Faltan datos del formulario",      { status: 400 }    );  }
  /* Crear un usuario */  try {    await auth.createUser({      email,      password,      displayName: name,    });  } catch (error: any) {    return new Response(      "Algo salió mal",      { status: 400 }    );  }  return redirect("/signin");};
```

Después de crear los endpoints del servidor para la autenticación, tu directorio del proyecto debería incluir estos nuevos archivos:
- 

> **Directoriosrc**

  - env.d.ts
  - 

> **Directoriofirebase**

    - client.ts
    - server.ts
  - 

> **Directoriopages**

    - 

> **Directorioapi**

      - 

> **Directorioauth**

        - **signin.ts**
        - **signout.ts**
        - **register.ts**
- .env
- astro.config.mjs
- package.json

### Creando páginas <a id="creando-páginas"></a>
[Sección titulada «Creando páginas»](#creando-páginas)

Crea las páginas que utilizarán los endpoints de Firebase:
- `src/pages/register` - contendrá un formulario para registrar un usuario
- `src/pages/signin` - contendrá un formulario para iniciar sesión un usuario
- `src/pages/dashboard` - contendrán un panel de control al que solo podrán acceder los usuarios autenticados

El ejemplo `src/pages/register.astro` a continuación incluye un formulario que enviará una solicitud `POST` al endpoint `/api/auth/register`. Este endpoint creará un nuevo usuario utilizando los datos del formulario y luego redireccionará al usuario a la página `/signin`.
*src/pages/register.astro*

```text
---import Layout from "../layouts/Layout.astro";---
<Layout title="Registro">  <h1>Registro</h1>  <p>¿Ya tienes una cuenta? <a href="/signin">Iniciar sesión</a></p>  <form action="/api/auth/register" method="post">    <label for="name">Nombre</label>    <input type="text" name="name" id="name" />    <label for="email" for="email">Correo electrónico</label>    <input type="email" name="email" id="email" />    <label for="password">Contraseña</label>    <input type="password" name="password" id="password" />    <button type="submit">Iniciar sesión</button>  </form></Layout>
```

`src/pages/signin.astro` utiliza la aplicación del servidor Firebase para verificar la cookie de sesión del usuario. Si el usuario está autenticado, la página redireccionará al usuario a la página `/dashboard`.
La página de ejemplo a continuación contiene un formulario que enviará una solicitud `POST` al endpoint `/api/auth/signin` con el token de ID generado por la aplicación cliente de Firebase.
El endpoint verificará el token de ID y creará una nueva cookie de sesión para el usuario. Luego, el endpoint redireccionará al usuario a la página `/dashboard`.
*src/pages/signin.astro*

```text
---import { app } from "../firebase/server";import { getAuth } from "firebase-admin/auth";import Layout from "../layouts/Layout.astro";
/* Verificar si el usuario está autenticado */const auth = getAuth(app);if (Astro.cookies.has("__session")) {  const sessionCookie = Astro.cookies.get("__session")!.value;  const decodedCookie = await auth.verifySessionCookie(sessionCookie);  if (decodedCookie) {    return Astro.redirect("/dashboard");  }}---
<Layout title="Iniciar sesión">  <h1>Iniciar sesión</h1>  <p>¿Eres nuevo aquí? <a href="/register">Crear una cuenta</a></p>  <form action="/api/auth/signin" method="post">    <label for="email" for="email">Correo electrónico</label>    <input type="email" name="email" id="email" />    <label for="password">Contraseña</label>    <input type="password" name="password" id="password" />    <button type="submit">Iniciar sesión</button>  </form></Layout><script>  import {    getAuth,    inMemoryPersistence,    signInWithEmailAndPassword,  } from "firebase/auth";  import { app } from "../firebase/client";
  const auth = getAuth(app);  // Esto evitará que el navegador almacene los datos de sesión  auth.setPersistence(inMemoryPersistence);
  const form = document.querySelector("form") as HTMLFormElement;  form.addEventListener("submit", async (e) => {    e.preventDefault();    const formData = new FormData(form);    const email = formData.get("email")?.toString();    const password = formData.get("password")?.toString();
    if (!email || !password) {      return;    }    const userCredential = await signInWithEmailAndPassword(      auth,      email,      password    );    const idToken = await userCredential.user.getIdToken();    const response = await fetch("/api/auth/signin", {      method: "GET",      headers: {        Authorization: `Bearer ${idToken}`,      },    });
    if (response.redirected) {      window.location.assign(response.url);    }  });</script>
```

`src/pages/dashboard.astro` verificará la cookie de sesión del usuario utilizando la aplicación del servidor de Firebase. Si el usuario no está autenticado, la página redireccionará al usuario a la página `/signin`.
La página de ejemplo a continuación muestra el nombre del usuario y un botón para cerrar sesión. Al hacer clic en el botón, se enviará una solicitud `GET` al endpoint `/api/auth/signout`.
El endpoint eliminará la cookie de sesión del usuario y redireccionará al usuario a la página `/signin`.
*src/pages/dashboard.astro*

```text
---import { app } from "../firebase/server";import { getAuth } from "firebase-admin/auth";import Layout from "../layouts/Layout.astro";
const auth = getAuth(app);
/* Verificar la sesión actual */if (!Astro.cookies.has("__session")) {  return Astro.redirect("/signin");}const sessionCookie = Astro.cookies.get("__session")!.value;const decodedCookie = await auth.verifySessionCookie(sessionCookie);const user = await auth.getUser(decodedCookie.uid);
if (!user) {  return Astro.redirect("/signin");}---
<Layout title="dashboard">  <h1>Bienvenido {user.displayName}</h1>  <p>Nos alegra verte aquí</p>  <form action="/api/auth/signout">    <button type="submit">Cerrar sesión</button>  </form></Layout>
```

### Agregando proveedores de OAuth <a id="agregando-proveedores-de-oauth"></a>
[Sección titulada «Agregando proveedores de OAuth»](#agregando-proveedores-de-oauth)

Para agregar proveedores de OAuth a tu aplicación, debes habilitarlos en la consola de Firebase.
En la consola de Firebase, ve a la sección de **Authentication** y haz clic en la pestaña de **Sign-in method** Luego, haz clic en el botón de **Add a new provider** y habilita los proveedores que deseas utilizar.
El ejemplo a continuación utiliza el proveedor **Google**.
Edita la página `signin.astro` para agregar:
- un botón para iniciar sesión con Google debajo del formulario existente.
- un event listener en el botón para manejar el proceso de inicio de sesión en el `<script>` existente.

*src/pages/signin.astro*

```text
---import { app } from "../firebase/server";import { getAuth } from "firebase-admin/auth";import Layout from "../layouts/Layout.astro";
/* Verificar si el usuario está autenticado */const auth = getAuth(app);if (Astro.cookies.has("__session")) {  const sessionCookie = Astro.cookies.get("__session")!.value;  const decodedCookie = await auth.verifySessionCookie(sessionCookie);  if (decodedCookie) {    return Astro.redirect("/dashboard");  }}---
<Layout title="Iniciar sesión">  <h1>Iniciar sesión</h1>  <p>¿Eres nuevo aquí? <a href="/register">Crear una cuenta</a></p>  <form action="/api/auth/signin" method="post">    <label for="email" for="email">Email</label>    <input type="email" name="email" id="email" />    <label for="password">Contraseña</label>    <input type="password" name="password" id="password" />    <button type="submit">Iniciar sesión</button>  </form>  <button id="google">Iniciar sesión con Google</button></Layout><script>  import {    getAuth,    inMemoryPersistence,    signInWithEmailAndPassword,    GoogleAuthProvider,    signInWithPopup,  } from "firebase/auth";  import { app } from "../firebase/client";
  const auth = getAuth(app);  auth.setPersistence(inMemoryPersistence);
  const form = document.querySelector("form") as HTMLFormElement;  form.addEventListener("submit", async (e) => {    e.preventDefault();    const formData = new FormData(form);    const email = formData.get("email")?.toString();    const password = formData.get("password")?.toString();
    if (!email || !password) {      return;    }    const userCredential = await signInWithEmailAndPassword(      auth,      email,      password    );    const idToken = await userCredential.user.getIdToken();    const response = await fetch("/api/auth/signin", {      headers: {        Authorization: `Bearer ${idToken}`,      },    });
    if (response.redirected) {      window.location.assign(response.url);    }  });
  const googleSignin = document.querySelector("#google") as HTMLButtonElement;  googleSignin.addEventListener("click", async () => {    const provider = new GoogleAuthProvider();    const userCredential = await signInWithPopup(auth, provider);    const idToken = await userCredential.user.getIdToken();    const res = await fetch("/api/auth/signin", {      headers: {        Authorization: `Bearer ${idToken}`,      },    });
    if (res.redirected) {      window.location.assign(res.url);    }  });</script>
```

Cuando se hace clic en el botón de inicio de sesión de Google, se abrirá una ventana emergente para iniciar sesión con Google. Una vez que el usuario inicie sesión, se enviará una solicitud `POST` al endpoint `/api/auth/signin` con el token de identificación generado por el proveedor de OAuth.
El endpoint verificará el token de identificación y creará una nueva cookie de sesión para el usuario. Luego, el endpoint redirigirá al usuario a la página `/dashboard`.
## Conectando a la base de datos Firestore. <a id="conectando-a-la-base-de-datos-firestore"></a>
[Sección titulada «Conectando a la base de datos Firestore.»](#conectando-a-la-base-de-datos-firestore)

### Prerrequesitos <a id="prerrequesitos-2"></a>
[Sección titulada «Prerrequesitos»](#prerrequesitos-2)

- Un proyecto Astro inicializado con Firebase según se describe en la sección [Inicializando Firebase en Astro](#inicializando-firebase-en-astro).
- Un proyecto de Firebase con una base de datos Firestore. Puedes seguir la [documentación de Firebase para crear un nuevo proyecto y configurar una base de datos Firestore](https://firebase.google.com/docs/firestore/quickstart).

En esta receta, la colección de Firestore se llamará **friends** y contendrá documentos con los siguientes campos:
- `id`: autogenerado por Firestore
- `name`: un campo de tipo string
- `age`: un campo de tipo number
- `isBestFriend`: un campo de tipo boolean

### Creando los endpoints del servidor <a id="creando-los-endpoints-del-servidor"></a>
[Sección titulada «Creando los endpoints del servidor»](#creando-los-endpoints-del-servidor)

Crea dos archivos nuevos en un directorio nuevo `src/pages/api/friends/`: `index.ts` y `[id].ts`. Estos crearán dos endpoints del servidor para interactuar con la base de datos Firestore de la siguiente manera:
- `` POST /api/friends ``: para crear un nuevo documento en la colección friends.
- `` POST /api/friends/:id ``: para actualizar un nuevo documento en la colección friends.
- `` DELETE /api/friends/:id ``: para eliminar un nuevo documento en la colección friends.

El archivo `index.ts` contendrá el código para crear un nuevo documento en la colección friends:
*src/pages/api/friends/index.ts*

```ts
import type { APIRoute } from "astro";import { app } from "../../../firebase/server";import { getFirestore } from "firebase-admin/firestore";
export const POST: APIRoute = async ({ request, redirect }) => {  const formData = await request.formData();  const name = formData.get("name")?.toString();  const age = formData.get("age")?.toString();  const isBestFriend = formData.get("isBestFriend") === "on";
  if (!name || !age) {    return new Response("Faltan campos obligatorios", {      status: 400,    });  }  try {    const db = getFirestore(app);    const friendsRef = db.collection("friends");    await friendsRef.add({      name,      age: parseInt(age),      isBestFriend,    });  } catch (error) {    return new Response("Algo salió mal", {      status: 500,    });  }  return redirect("/dashboard");};
```

El archivo `[id].ts` contendrá el código para actualizar y eliminar un documento en la colección friends:
*src/pages/api/friends/\[id\].ts*

```ts
import type { APIRoute } from "astro";import { app } from "../../../firebase/server";import { getFirestore } from "firebase-admin/firestore";
const db = getFirestore(app);const friendsRef = db.collection("friends");
export const POST: APIRoute = async ({ params, redirect, request }) => {  const formData = await request.formData();  const name = formData.get("name")?.toString();  const age = formData.get("age")?.toString();  const isBestFriend = formData.get("isBestFriend") === "on";
  if (!name || !age) {    return new Response("Faltan campos obligatorios", {      status: 400,    });  }
  if (!params.id) {    return new Response("No se puede encontrar el amigo", {      status: 404,    });  }
  try {    await friendsRef.doc(params.id).update({      name,      age: parseInt(age),      isBestFriend,    });  } catch (error) {    return new Response("Algo salió mal", {      status: 500,    });  }  return redirect("/dashboard");};
export const DELETE: APIRoute = async ({ params, redirect }) => {  if (!params.id) {    return new Response("No se puede encontrar el amigo", {      status: 404,    });  }
  try {    await friendsRef.doc(params.id).delete();  } catch (error) {    return new Response("Algo salió mal", {      status: 500,    });  }  return redirect("/dashboard");};
```

Después de crear los endpoints del servidor para Firestore, tu directorio de proyecto debería incluir estos nuevos archivos:
- 

> **Directoriosrc**

  - env.d.ts
  - 

> **Directoriofirebase**

    - client.ts
    - server.ts
  - 

> **Directoriopages**

    - 

> **Directorioapi**

      - 

> **Directoriofriends**

        - **index.ts**
        - **\[id\].ts**
- .env
- astro.config.mjs
- package.json

### Creando páginas <a id="creando-páginas-1"></a>
[Sección titulada «Creando páginas»](#creando-páginas-1)

Crea las páginas que utilizarán los endpoints de Firestore:
- `src/pages/add.astro` - contendrá un formulario para agregar un nuevo amigo.
- `src/pages/edit/[id].ts` - contendrá un formulario para editar un amigo y un botón para eliminar un amigo.
- `src/pages/friend/[id].ts` - contendrá los detalles de un amigo.
- `src/pages/dashboard.astro` - mostrará una lista de amigos.

#### Agrega un nuevo registro. <a id="agrega-un-nuevo-registro"></a>
[Sección titulada «Agrega un nuevo registro.»](#agrega-un-nuevo-registro)

El ejemplo `src/pages/add.astro` a continuación incluye un formulario que enviará una solicitud `POST` al endpoint `/api/friends`. Este endpoint creará un nuevo amigo utilizando los datos del formulario y luego redireccionará al usuario a la página `/dashboard`.
*src/pages/add.astro*

```text
---import Layout from "../layouts/Layout.astro";---
<Layout title="Agregar un nuevo amigo">  <h1>Agregar un nuevo amigo</h1>  <form method="post" action="/api/friends">    <label for="name">Nombre</label>    <input type="text" id="name" name="name" />    <label for="age">Edad</label>    <input type="number" id="age" name="age" />    <label for="isBestFriend">¿Es mejor amigo?</label>    <input type="checkbox" id="isBestFriend" name="isBestFriend" />    <button type="submit">Añadir amigo</button>  </form></Layout>
```

#### Editar o eliminar un registro. <a id="editar-o-eliminar-un-registro"></a>

`src/pages/edit/[id].astro` contendrá un formulario para editar los datos de un amigo y un botón para eliminar un amigo. Al enviarlo, esta página enviará una solicitud `POST` al endpoint `/api/friends/:id` para actualizar los datos de un amigo.
Si el usuario hace clic en el botón de eliminar, esta página enviará una solicitud `DELETE` al endpoint `/api/friends/:id` para eliminar a un amigo.
*src/pages/edit/\[id\].astro*

```text
---import Layout from "../../layouts/Layout.astro";import { app } from "../../firebase/server";import { getFirestore } from "firebase-admin/firestore";
interface Friend {  name: string;  age: number;  isBestFriend: boolean;}
const { id } = Astro.params;
if (!id) {  return Astro.redirect("/404");}
const db = getFirestore(app);const friendsRef = db.collection("friends");const friendSnapshot = await friendsRef.doc(id).get();
if (!friendSnapshot.exists) {  return Astro.redirect("/404");}
const friend = friendSnapshot.data() as Friend;---
<Layout title="Editar {friend.name}">  <h1>Editar {friend.name}</h1>  <p>Aquí puedes editar o borrar los datos de tus amigos.</p>  <form method="post" action={`/api/friends/${id}`}>    <label for="name">Nombre</label>    <input type="text" id="name" name="name" value={friend.name} />    <label for="age">Edad</label>    <input type="number" id="age" name="age" value={friend.age} />    <label for="isBestFriend">¿Es mejor amigo?</label>    <input      type="checkbox"      id="isBestFriend"      name="isBestFriend"      checked={friend.isBestFriend}    />    <button type="submit">Editar amigo</button>  </form>  <button type="button" id="delete-document">Eliminar</button></Layout><script>  const deleteButton = document.getElementById(    "delete-document"  ) as HTMLButtonElement;  const url = document.querySelector("form")?.getAttribute("action") as string;  deleteButton.addEventListener("click", async () => {    const response = await fetch(url, {      method: "DELETE",    });    if (response.redirected) {      window.location.assign(response.url);    }  });</script>
```

#### Mostrar un registro individual <a id="mostrar-un-registro-individual"></a>
[Sección titulada «Mostrar un registro individual»](#mostrar-un-registro-individual)

El archivo `src/pages/friend/[id].astro` mostrará los detalles de un amigo.
*src/pages/friend/\[id\].astro*

```text
---import Layout from "../../layouts/Layout.astro";import { app } from "../../firebase/server";import { getFirestore } from "firebase-admin/firestore";
interface Friend {  name: string;  age: number;  isBestFriend: boolean;}
const { id } = Astro.params;
if (!id) {  return Astro.redirect("/404");}
const db = getFirestore(app);const friendsRef = db.collection("friends");const friendSnapshot = await friendsRef.doc(id).get();
if (!friendSnapshot.exists) {  return Astro.redirect("/404");}
const friend = friendSnapshot.data() as Friend;---
<Layout title={friend.name}>  <h1>{friend.name}</h1>  <p>Edad: {friend.age}</p>  <p>Es mejor amigo: {friend.isBestFriend ? "Si" : "No"}</p></Layout>
```

#### Mostrar una lista de registros con un botón de edición <a id="mostrar-una-lista-de-registros-con-un-botón-de-edición"></a>
[Sección titulada «Mostrar una lista de registros con un botón de edición»](#mostrar-una-lista-de-registros-con-un-botón-de-edición)

Finalmente, `src/pages/dashboard.astro` mostrará una lista de amigos. Cada amigo tendrá un enlace a su página de detalles y un botón de edición que redirigirá al usuario a la página de edición.
*src/pages/dashboard.astro*

```text
---import { app } from "../firebase/server";import { getFirestore } from "firebase-admin/firestore";import Layout from "../layouts/Layout.astro";
interface Friend {  id: string;  name: string;  age: number;  isBestFriend: boolean;}
const db = getFirestore(app);const friendsRef = db.collection("friends");const friendsSnapshot = await friendsRef.get();const friends = friendsSnapshot.docs.map((doc) => ({  id: doc.id,  ...doc.data(),})) as Friend[];---
<Layout title="Mis amigos">  <h1>Amigos</h1>  <ul>    {      friends.map((friend) => (        <li>          <a href={`/friend/${friend.id}`}>{friend.name}</a>          <span>({friend.age})</span>          <strong>{friend.isBestFriend ? "Mejor amigo" : "Amigo"}</strong>          <a href={`/edit/${friend.id}`}>Editar</a>        </li>      ))    }  </ul></Layout>
```

Después de crear todas las páginas, deberías tener la siguiente estructura de archivos:
- 

> **Directoriosrc**

  - env.d.ts
  - 

> **Directoriofirebase**

    - client.ts
    - server.ts
  - 

> **Directoriopages**

    - dashboard.astro
    - add.astro
    - 

> **Directorioedit**

      - \[id\].astro
    - 

> **Directoriofriend**

      - \[id\].astro
    - 

> **Directorioapi**

      - 

> **Directoriofriends**

        - index.ts
        - \[id\].ts
- .env
- astro.config.mjs
- package.json

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Aplicación de ejmplo de Astro y Firebase con SSR](https://github.com/kevinzunigacuellar/astro-firebase)
- [Usando Firebase Realtime Database en Astro con Vue: Guía paso a paso](https://www.launchfa.st/blog/vue-astro-firebase-realtime-database)

## Más guías de servicios backend

- 
- 
	
			![](/logos/appwriteio.svg)

### [
				Appwrite
			](/es/guides/backend/appwrite/)
- 
- 
		
	
			![](/logos/axiom.svg)

### [
				Axiom
			](/es/guides/backend/axiom/)
- 
- 
		
	
			![](/logos/firebase.svg)

### [
				Firebase
			](/es/guides/backend/firebase/)
- 
- 
		
	
			![](/logos/neon.svg)

### [
				Neon
			](/es/guides/backend/neon/)
- 
- 
		
	
			![](/logos/prisma.svg)

### [
				Prisma Postgres
			](/es/guides/backend/prisma-postgres/)
- 
- 
		
	
			![](/logos/scalekit.svg)

### [
				Scalekit
			](/es/guides/backend/scalekit/)
- 
- 
		
	
			![](/logos/sentry.svg)

### [
				Sentry
			](/es/guides/backend/sentry/)
- 
- 
		
	
			![](/logos/supabase.svg)

### [
				Supabase
			](/es/guides/backend/supabase/)
- 
- 
		
	
			![](/logos/turso.svg)

### [
				Turso
			](/es/guides/backend/turso/)
- 
- 
		
	
			![](/logos/xata.svg)

### [
				Xata
			](/es/guides/backend/xata/)
Recipes
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)