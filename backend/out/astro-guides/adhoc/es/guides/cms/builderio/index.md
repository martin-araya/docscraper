---
title: Builder.io y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/builderio
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.724514Z'
content_hash: 0c13d8b18a9c770745a65e3f49cc95df3b8970843fb8ad6dd8a4d663d405724b
breadcrumbs: []
parent: null
order: 18
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.724514+00:00'
---

# Builder.io y Astro <a id="_top"></a>

[Builder.io](https://www.builder.io/) es un CMS visual que admite la edición de contenido mediante arrastrar y soltar para la construcción de sitios web.
Esta receta te mostrará cómo conectar tu espacio de Builder a Astro sin necesidad de JavaScript del lado del cliente.
## Prerequisitos <a id="prerequisitos"></a>
[Sección titulada «Prerequisitos»](#prerequisitos)

Para empezar, necesitarás lo siguiente:
- **Una cuenta y un espacio en Builder** - Si aún no tienes una cuenta, [regístrate gratis](https://www.builder.io/) y crea un nuevo espacio. Si ya tienes un espacio con Builder, siéntete libre de usarlo, pero tendrás que modificar el código para que coincida con el nombre del modelo (`blogpost`) y los campos de datos personalizados.
- **Una llave de API de Builder** - Esta llave pública se usará para obtener tu contenido de Builder. [Lee la guía de Builder sobre cómo encontrar tu llave](https://www.builder.io/c/docs/using-your-api-key#finding-your-public-api-key).

## Configuración de credenciales <a id="configuración-de-credenciales"></a>
[Sección titulada «Configuración de credenciales»](#configuración-de-credenciales)

Para agregar tu llave de API de Builder y el nombre de tu modelo de Builder a Astro, crea un archivo `.env` en la raíz de tu proyecto (si no existe ya) y agrega las siguientes variables:
*.env*

```ini
BUILDER_API_PUBLIC_KEY=YOUR_API_KEYBUILDER_BLOGPOST_MODEL='blogpost'
```

Ahora, deberías poder usar esta llave de API en tu proyecto.
Si deseas tener IntelliSense para tus variables de entorno, puedes crear un archivo `env.d.ts` en el directorio `src/` y configurar `ImportMetaEnv` de la siguiente manera:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly BUILDER_API_PUBLIC_KEY: string;}
```

Tu proyecto hasta este momento debería incluir estos archivos:
- 

> **Directoriosrc/**

  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json
Aprende más sobre [variables de entorno](/es/guides/environment-variables/) y los archivos `.env` en Astro.

## Creando un blog con Astro y Builder <a id="creando-un-blog-con-astro-y-builder"></a>
[Sección titulada «Creando un blog con Astro y Builder»](#creando-un-blog-con-astro-y-builder)

### Creación de un modelo para una entrada de blog <a id="creación-de-un-modelo-para-una-entrada-de-blog"></a>
[Sección titulada «Creación de un modelo para una entrada de blog»](#creación-de-un-modelo-para-una-entrada-de-blog)

Las instrucciones a continuación crean un blog de Astro usando un modelo de Builder (Tipo: “Sección”) llamado `blogpost` que contiene dos campos de texto requeridos: `title` y `slug`.
En la aplicación de Builder crea el modelo que representará una entrada de blog: ve a la pestaña **Models** y haz clic en el botón **+ Create Model** para crear un modelo con los siguientes campos y valores:
- **Type:** Section
- **Name:** “blogpost”
- **Description:** “Este modelo es para una entrada de blog”

En tu nuevo modelo, usa el botón **+ New Custom Field** para crear 2 nuevos campos:
1. Text field

(dejar los otros parámetros como sus valores predeterminados)

  - **Name:** “title”
  - **Required:** Yes
  - **Default value** “Olvidé ponerle un título”
2. Text field

(dejar los otros parámetros como sus valores predeterminados)

  - **Name:** “slug”
  - **Required:** Yes
  - **Default value** “algunos-slugs-toman-su-tiempo”

Luego haz clic en el botón **Save** en la esquina superior derecha.
### Configuración de la vista previa <a id="configuración-de-la-vista-previa"></a>
[Sección titulada «Configuración de la vista previa»](#configuración-de-la-vista-previa)

Para usar el editor visual de Builder, crea la página `src/pages/builder-preview.astro` que renderizará el componente especial `<builder-component>`:
- 

> **Directoriosrc/**

  - 

> **Directoriopages/**

    - **builder-preview.astro**
  - env.d.ts
- .env
- astro.config.mjs
- package.json

Luego agrega el siguiente contenido:
*src/pages/builder-preview.astro*

```text
---const builderAPIpublicKey = import.meta.env.BUILDER_API_PUBLIC_KEY;const builderModel = import.meta.env.BUILDER_BLOGPOST_MODEL;---
<html lang="es">  <head>    <title>Vista previa para builder.io</title>  </head>  <body>    <header>Este es tu encabezado</header>
    <builder-component model={builderModel} api-key={builderAPIpublicKey}    ></builder-component>    <script async src="https://cdn.builder.io/js/webcomponents"></script>
    <footer>Este es tu pie de página</footer>  </body></html>
```

En el ejemplo anterior, `<builder-component>` le dice a Builder dónde insertar el contenido de tu CMS.
#### Configuración de la nueva ruta como la URL de vista previa <a id="configuración-de-la-nueva-ruta-como-la-url-de-vista-previa"></a>
[Sección titulada «Configuración de la nueva ruta como la URL de vista previa»](#configuración-de-la-nueva-ruta-como-la-url-de-vista-previa)

1. Copia la URL completa de tu vista previa, incluyendo el protocolo, en tu portapapeles (por ejemplo, `` https://{tu host}/builder-preview ``).
2. Ve a la pestaña **Models** en tu espacio de Builder, selecciona el modelo que has creado y pega la URL del paso 1 en el campo **Preview URL**. Asegúrate de que la URL esté completa e incluya el protocolo, por ejemplo `https://`.
3. Haz clic en el botón **Save** en la esquina superior derecha.

#### Prueba de la configuración de la URL de vista previa <a id="prueba-de-la-configuración-de-la-url-de-vista-previa"></a>
[Sección titulada «Prueba de la configuración de la URL de vista previa»](#prueba-de-la-configuración-de-la-url-de-vista-previa)

1. Asegúrate de que tu sitio esté en línea (por ejemplo, tu servidor de desarrollo está en ejecución) y que la ruta `/builder-preview` esté funcionando.
2. En tu espacio de Builder bajo la pestaña **Content**, haz clic en **New** para crear una nueva entrada de contenido para tu modelo `blogpost`.
3. En el editor de Builder que acabas de abrir, deberías poder ver la página `builder-preview.astro` con un gran botón **Add Block** en el medio.

### Creación de una entrada de blog <a id="creación-de-una-entrada-de-blog"></a>
[Sección titulada «Creación de una entrada de blog»](#creación-de-una-entrada-de-blog)

1. En el editor visual de Builder, crea una nueva entrada de contenido con los siguientes valores:

  - **title:** ‘¡Primer articulo, woohoo!’
  - **slug:** ‘primer-articulo-woohoo’
2. Completa tu entrada usando el botón **Add Block** y agrega un campo de texto con algo de contenido para la entrada.
3. En el campo de texto sobre el editor, dale un nombre a tu entrada. Así es como se listará en la aplicación de Builder.
4. Cuando estés listo, haz clic en el botón **Publish** en la esquina superior derecha.
5. Crea tantas entradas como desees, asegurándote de que todas las entradas de contenido contengan un `title` y un `slug` así como algo de contenido para la entrada.

### Mostrar una lista de entradas de blog <a id="mostrar-una-lista-de-entradas-de-blog"></a>
[Sección titulada «Mostrar una lista de entradas de blog»](#mostrar-una-lista-de-entradas-de-blog)

Agrega la siguiente información a `src/pages/index.astro` para poder obtener y mostrar una lista de todos los títulos de las entradas, cada uno enlazando a su propia página:
*src/pages/index.astro*

```text
---const builderAPIpublicKey = import.meta.env.BUILDER_API_PUBLIC_KEY;const builderModel = import.meta.env.BUILDER_BLOGPOST_MODEL;
const { results: posts } = await fetch(  `https://cdn.builder.io/api/v3/content/${builderModel}?${new URLSearchParams({    apiKey: builderAPIpublicKey,    fields: ["data.slug", "data.title"].join(","),    cachebust: "true",  }).toString()}`)  .then((res) => res.json())  .catch();---
<html lang="es">  <head>    <title>Índice de Blog</title>  </head>  <body>    <ul>      {        posts.flatMap((post: any) => (          <li>            <a href={`/posts/${post.data.slug}`}>{post.data.title}</a>          </li>        ))      }    </ul>  </body></html>
```

Obteniendo datos a través de la API de contenido devuelve un array de objetos que contienen datos para cada entrada. El parámetro de consulta `fields` le dice a Builder qué datos se incluyen (ver código resaltado). `slug` y `title` deben coincidir con los nombres de los campos de datos personalizados que has agregado a tu modelo de Builder.
El array `posts` devuelto por la solicitud de recuperación muestra una lista de títulos de entradas de blog en la página de inicio. Las rutas de página individuales se crearán en el siguiente paso.
¡Ve a tu ruta de índice y deberías poder ver una lista de enlaces, cada uno con el título de una entrada de blog!
### Mostrar una entrada de blog individual <a id="mostrar-una-entrada-de-blog-individual"></a>
[Sección titulada «Mostrar una entrada de blog individual»](#mostrar-una-entrada-de-blog-individual)

Crea la página `src/pages/posts/[slug].astro` que [generará dinámicamente una página](/es/guides/routing/#rutas-din%C3%A1micas) para cada entrada.
- 

> **Directoriosrc/**

  - 

> **Directoriopages/**

    - index.astro
    - 

> **Directorioposts/**

      - **\[slug\].astro**
  - env.d.ts
- .env
- astro.config.mjs
- package.json

Este archivo debe contener:
- Una función [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths) para obtener información de `slug` de Builder y crear una ruta estática para cada entrada de blog.
- Una función `fetch()` a la API de Builder usando el identificador `slug` para devolver el contenido de la entrada y los metadatos (por ejemplo, un `title`).
- Un componente `` <Fragment /> `` en la plantilla para renderizar el contenido de la entrada como HTML.

Cada uno de estos se destaca en el siguiente fragmento de código.
*src/pages/posts/\[slug\].astro*

```text
---export async function getStaticPaths() {  const builderModel = import.meta.env.BUILDER_BLOGPOST_MODEL;  const builderAPIpublicKey = import.meta.env.BUILDER_API_PUBLIC_KEY;  const { results: posts } = await fetch(    `https://cdn.builder.io/api/v3/content/${builderModel}?${new URLSearchParams(      {        apiKey: builderAPIpublicKey,        fields: ["data.slug", "data.title"].join(","),        cachebust: "true",      },    ).toString()}`  )    .then((res) => res.json())    .catch    // ...atrapa algunos errores...);    ();  return posts.map((post: any) => ({    params: { slug: post.data.slug },    props: { title: post.data.title },  }))}const { slug } = Astro.params;const { title } = Astro.props;const builderModel = import.meta.env.BUILDER_BLOGPOST_MODEL;const builderAPIpublicKey = import.meta.env.BUILDER_API_PUBLIC_KEY;// La API de Builder requiere este campo, pero para este caso de uso, la URL no parece importar - la API devuelve el mismo HTMLconst encodedUrl = encodeURIComponent("moot");const { html: postHTML } = await fetch(  `https://cdn.builder.io/api/v1/qwik/${builderModel}?${new URLSearchParams({    apiKey: builderAPIpublicKey,    url: encodedUrl,    "query.data.slug": slug,    cachebust: "true",  }).toString()}`,)  .then((res) => res.json())  .catch();---
<html lang="es">  <head>    <title>{title}</title>  </head>  <body>    <header>Este es tu encabezado</header>    <article>      <Fragment set:html={postHTML} />    </article>    <footer>Este es tu pie de página</footer>  </body></html>
```

Ahora cuando hagas clic en un enlace en tu ruta de índice, serás llevado a la página de entrada de blog individual.
### Publicación de tu sitio <a id="publicación-de-tu-sitio"></a>
[Sección titulada «Publicación de tu sitio»](#publicación-de-tu-sitio)

Para desplegar tu sitio, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones para tu proveedor de alojamiento preferido.
#### Reconstrucción en cambios de Builder <a id="reconstrucción-en-cambios-de-builder"></a>
[Sección titulada «Reconstrucción en cambios de Builder»](#reconstrucción-en-cambios-de-builder)

Si tu proyecto está usando el modo estático predeterminado de Astro, necesitarás configurar un webhook para desencadenar una nueva compilación cuando tu contenido cambie. Si estás usando Netlify o Vercel como tu proveedor de alojamiento, puedes usar su función de webhook para desencadenar una nueva compilación cada vez que hagas clic en **Publish** en el editor de Builder.
##### Netlify <a id="netlify"></a>
[Sección titulada «Netlify»](#netlify)

1. Ve a tu panel de control del sitio, luego **Site Settings** y haz clic en **Build & deploy**.
2. Bajo la pestaña **Continuous Deployment**, encuentra la sección **Build hooks** y haz clic en **Add build hook**.
3. Proporciona un nombre para tu webhook y selecciona la rama en la que deseas desencadenar la compilación. Haz clic en **Save** y copia la URL generada.

##### Vercel <a id="vercel"></a>
[Sección titulada «Vercel»](#vercel)

1. Ve a tu panel de control del proyecto y haz clic en **Settings**.
2. Bajo la pestaña **Git**, encuentra la sección **Deploy Hooks** y haz clic en **Add deploy hook**.
3. Proporciona un nombre para tu webhook y selecciona la rama en la que deseas desencadenar la compilación. Haz clic en **Add** y copia la URL generada.

##### Agregar un webhook a Builder <a id="agregar-un-webhook-a-builder"></a>
[Sección titulada «Agregar un webhook a Builder»](#agregar-un-webhook-a-builder)

1. En el panel de control de Builder, ve a tu modelo **`blogpost`**. Bajo **Show More Options**, selecciona **Edit Webhooks** en la parte inferior.
2. Agrega un nuevo webhook haciendo clic en **Webhook**. Pega la URL generada por tu proveedor de alojamiento en el campo **Url**.
3. Haz clic en **Show Advanced** debajo del campo de URL y activa la opción para seleccionar **Disable Payload**. Con el payload deshabilitado, Builder envía una solicitud POST más simple a tu proveedor de alojamiento, lo que puede ser útil a medida que tu sitio crece. Haz clic en **Done** para guardar esta selección.

Con este webhook en su lugar, cada vez que hagas clic en el botón **Publish** en el editor de Builder, tu proveedor de alojamiento reconstruirá tu sitio - y Astro recuperará los datos recién publicados para ti. ¡No hay nada que hacer más que relajarse y publicar ese dulce contenido!
## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- Checa [el proyecto de inicio oficial de Builder.io](https://github.com/BuilderIO/builder/tree/main/examples/astro-solidjs), que utiliza Astro y SolidJS.
- La [guía de inicio rápido oficial de Builder](https://www.builder.io/c/docs/quickstart#step-1-add-builder-as-a-dependency) cubre tanto el uso de la API REST como la recuperación de datos a través de una integración con un framework de JavaScript como Qwik, React o Vue.
- [El explorador de API de Builder](https://builder.io/api-explorer) puede ayudarte si necesitas solucionar problemas con tus llamadas a la API.

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- Lee [Conectando el CMS visual de Builder.io a Astro](https://www.hamatoyogi.dev/blog/astro-log/connecting-builderio-to-astro) por Yoav Ganbar.

## Más guías de CMS

### Socios de CMS destacados

- 
- 
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)

- Git-based CMS built for speed, security, and zero headaches.
### Todas las guías de CMS

- 
- 
	
			![](/logos/apostrophecms.svg)

### [
				ApostropheCMS
			](/es/guides/cms/apostrophecms/)
- 
- 
		
	
			![](/logos/builderio.svg)

### [
				Builder.io
			](/es/guides/cms/builderio/)
- 
- 
		
	
			![](/logos/buttercms.svg)

### [
				ButterCMS
			](/es/guides/cms/buttercms/)
- 
- 
		
	
			![](/logos/caisy.svg)

### [
				Caisy
			](/es/guides/cms/caisy/)
- 
- 
		
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)
- 
- 
		
	
			![](/logos/contentful.svg)

### [
				Contentful
			](/es/guides/cms/contentful/)
- 
- 
		
	
			![](/logos/cosmic.svg)

### [
				Cosmic
			](/es/guides/cms/cosmic/)
- 
- 
		
	
			![](/logos/craft-cms.svg)

### [
				Craft CMS
			](/es/guides/cms/craft-cms/)
- 
- 
		
	
			![](/logos/craft-cross-cms.svg)

### [
				Craft Cross CMS
			](/es/guides/cms/craft-cross-cms/)
- 
- 
		
	
			![](/logos/crystallize.svg)

### [
				Crystallize
			](/es/guides/cms/crystallize/)
- 
- 
		
	
			![](/logos/datocms.svg)

### [
				DatoCMS
			](/es/guides/cms/datocms/)
- 
- 
		
	
			![](/logos/decap-cms.svg)

### [
				Decap CMS
			](/es/guides/cms/decap-cms/)
- 
- 
		
	
			![](/logos/directus.svg)

### [
				Directus
			](/es/guides/cms/directus/)
- 
- 
		
	
			![](/logos/drupal.svg)

### [
				Drupal
			](/es/guides/cms/drupal/)
- 
- 
		
	
			![](/logos/emdash.svg)

### [
				EmDash
			](/es/guides/cms/emdash/)
- 
- 
		
	
			![](/logos/flotiq.svg)

### [
				Flotiq
			](/es/guides/cms/flotiq/)
- 
- 
		
	
			![](/logos/frontmatter-cms.svg)

### [
				Front Matter CMS
			](/es/guides/cms/frontmatter-cms/)
- 
- 
		
	
			![](/logos/ghost.png)

### [
				Ghost
			](/es/guides/cms/ghost/)
- 
- 
		
	
			![](/logos/gitcms.svg)

### [
				GitCMS
			](/es/guides/cms/gitcms/)
- 
- 
		
	
			![](/logos/hackmd.svg)

### [
				HackMD
			](/es/guides/cms/hackmd/)
- 
- 
		
	
			![](/logos/hashnode.png)

### [
				Hashnode
			](/es/guides/cms/hashnode/)
- 
- 
		
	
			![](/logos/hygraph.svg)

### [
				Hygraph
			](/es/guides/cms/hygraph/)
- 
- 
		
	
			![](/logos/jekyllpad.svg)

### [
				JekyllPad
			](/es/guides/cms/jekyllpad/)
- 
- 
		
	
			![](/logos/keystatic.svg)

### [
				Keystatic
			](/es/guides/cms/keystatic/)
- 
- 
		
	
			![](/logos/keystonejs.svg)

### [
				KeystoneJS
			](/es/guides/cms/keystonejs/)
- 
- 
		
	
			![](/logos/kontent-ai.svg)

### [
				Kontent.ai
			](/es/guides/cms/kontent-ai/)
- 
- 
		
	
			![](/logos/microcms.svg)

### [
				microCMS
			](/es/guides/cms/microcms/)
- 
- 
		
	
			![](/logos/optimizely.svg)

### [
				Optimizely CMS
			](/es/guides/cms/optimizely/)
- 
- 
		
	
			![](/logos/pages-cms.svg)

### [
				Pages CMS
			](/es/guides/cms/pages-cms/)
- 
- 
		
	
			![](/logos/payload.svg)

### [
				Payload CMS
			](/es/guides/cms/payload/)
- 
- 
		
	
			![](/logos/preprcms.svg)

### [
				Prepr CMS
			](/es/guides/cms/preprcms/)
- 
- 
		
	
			![](/logos/prismic.svg)

### [
				Prismic
			](/es/guides/cms/prismic/)
- 
- 
		
	
			![](/logos/sanity.svg)

### [
				Sanity
			](/es/guides/cms/sanity/)
- 
- 
		
	
			![](/logos/sitecore.svg)

### [
				Sitecore XM
			](/es/guides/cms/sitecore/)
- 
- 
		
	
			![](/logos/sitepins.svg)

### [
				Sitepins
			](/es/guides/cms/sitepins/)
- 
- 
		
	
			![](/logos/spinal.svg)

### [
				Spinal
			](/es/guides/cms/spinal/)
- 
- 
		
	
			![](/logos/statamic.svg)

### [
				Statamic
			](/es/guides/cms/statamic/)
- 
- 
		
	
			![](/logos/storyblok.svg)

### [
				Storyblok
			](/es/guides/cms/storyblok/)
- 
- 
		
	
			![](/logos/strapi.svg)

### [
				Strapi
			](/es/guides/cms/strapi/)
- 
- 
		
	
			![](/logos/studiocms.svg)

### [
				StudioCMS
			](/es/guides/cms/studiocms/)
- 
- 
		
	
			![](/logos/tina-cms.svg)

### [
				TinaCMS
			](/es/guides/cms/tina-cms/)
- 
- 
		
	
			![](/logos/umbraco.svg)

### [
				Umbraco
			](/es/guides/cms/umbraco/)
- 
- 
		
	
			![](/logos/vault-cms.svg)

### [
				Vault CMS
			](/es/guides/cms/vault-cms/)
- 
- 
		
	
			![](/logos/wordpress.svg)

### [
				WordPress
			](/es/guides/cms/wordpress/)
- 
- 
		
	
			![](/logos/zero.svg)

### [
				Zero
			](/es/guides/cms/zero/)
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