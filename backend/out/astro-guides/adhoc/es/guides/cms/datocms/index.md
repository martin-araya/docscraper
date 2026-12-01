---
title: DatoCMS y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/datocms
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:43.385198Z'
content_hash: 2d4df72d541ca87fd8c44c3738c70c6adf578334ea1f2a71d683c665c4308484
breadcrumbs: []
parent: null
order: 27
license: null
source_type: file
extracted_at: '2026-11-30T21:39:43.385198+00:00'
---

# DatoCMS y Astro <a id="_top"></a>

[DatoCMS](https://datocms.com/) es un CMS headless basado en la web para gestionar contenido digital para tus sitios y aplicaciones.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

En esta guía, obtendrás datos de contenido de DatoCMS en tu proyecto de Astro y luego los mostrarás en una página.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para empezar, necesitarás tener lo siguiente:
- **Un proyecto de Astro** - Si aún no tienes un proyecto de Astro, puedes seguir las instrucciones en nuestra [guía de instalación](/es/install-and-setup/).
- **Una cuenta y un proyecto de DatoCMS** - Si no tienes una cuenta, puedes [registrarte para obtener una cuenta gratuita](https://dashboard.datocms.com/signup).
- **La clave de API de solo lectura para tu proyecto de DatoCMS** - Puedes encontrarla en el panel de administración de tu proyecto, en “Settings” \> “API Tokens”.

## Configuración de las credenciales <a id="configuración-de-las-credenciales"></a>
[Sección titulada «Configuración de las credenciales»](#configuración-de-las-credenciales)

Crea un nuevo archivo (si aún no existe) llamado `.env` en la raíz de tu proyecto de Astro. Añade una nueva variable de entorno de la siguiente manera, utilizando la clave de API que se encuentra en el panel de administración de DatoCMS:
*.env*

```ini
DATOCMS_API_KEY=YOUR_API_KEY
```

Para soporte de TypeScript, declara el tipado de esta variable de entorno en el archivo `env.d.ts` en la carpeta `src/`. Si este archivo no existe, puedes crearlo y agregar lo siguiente:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly DATOCMS_API_KEY: string;}
```

Tu directorio raíz ahora debería incluir estos archivos:
- 

> **Directoriosrc/**

  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json
Aprende más sobre las [variables de entorno](/es/guides/environment-variables/) y los archivos `.env` en Astro.

## Crear un modelo en DatoCMS <a id="crear-un-modelo-en-datocms"></a>
[Sección titulada «Crear un modelo en DatoCMS»](#crear-un-modelo-en-datocms)

En el panel de administración de DatoCMS de tu proyecto, navega a “Settings” \> “Models” y crea un nuevo modelo llamado “Home” con la opción “Single Instance” seleccionada. Esto creará una página de inicio para tu proyecto. En este modelo, añade un nuevo campo de texto para el título de la página.
Navega a la pestaña “Content” en tu proyecto y haz clic en tu página de inicio recién creada. Ahora puedes añadir un título. Guarda la página y continúa.
## Obteniendo datos <a id="obteniendo-datos"></a>
[Sección titulada «Obteniendo datos»](#obteniendo-datos)

En tu proyecto de Astro, navega a la página que obtendrá y mostrará el contenido de tu CMS. Añade la siguiente consulta para obtener el contenido de `home` usando la API GraphQL de DatoCMS.
Este ejemplo muestra el título de la página desde DatoCMS en `src/pages/index.astro`:
*src/pages/index.astro*

```text
---const response = await fetch('https://graphql.datocms.com/', {  method: 'POST',  headers: {    'Content-Type': 'application/json',    Accept: 'application/json',    Authorization: `Bearer ${import.meta.env.DATOCMS_API_KEY}`,  },  body: JSON.stringify({    query: `query Homepage {          home {            title          }        }      `,  }),});
const json = await response.json();const data = json.data.home;---
<h1>{data.title}</h1>
```

Esta consulta GraphQL obtendrá el campo `title` en la página `home` de tu proyecto de DatoCMS. Al actualizar tu navegador, deberías ver el título en tu página.
## Añadiendo bloques dinámicos de contenido modular <a id="añadiendo-bloques-dinámicos-de-contenido-modular"></a>
[Sección titulada «Añadiendo bloques dinámicos de contenido modular»](#añadiendo-bloques-dinámicos-de-contenido-modular)

Si tu proyecto de DatoCMS incluye [contenido modular](https://www.datocms.com/docs/content-modelling/modular-content), entonces necesitarás construir un componente `.astro` correspondiente para cada bloque de contenido (p. ej., una sección de texto, un video, un bloque de citas, etc.) que el campo modular permita en tu proyecto.
El siguiente ejemplo es un componente de Astro `` <Text /> `` para mostrar un bloque de “Texto de múltiples párrafos” de DatoCMS.
*src/components/Text.astro*

```text
---export interface TextProps {  text: string}
export interface Props {  item: TextProps}
const { item } = Astro.props;---
<div set:html={item.text} />
```

Para obtener estos bloques, edita tu consulta GraphQL para incluir el bloque de contenido modular que creaste en DatoCMS.
En este ejemplo, el bloque de contenido modular se llama **content** en DatoCMS. Esta consulta también incluye el `_modelApiKey` único de cada elemento para verificar qué bloque se debe mostrar en el campo modular, según el bloque elegido por el autor del contenido en el editor de DatoCMS. Usa una declaración switch en la plantilla de Astro para permitir el renderizado dinámico basado en los datos recibidos de la consulta.
El siguiente ejemplo representa un bloque de contenido modular de DatoCMS que permite al autor elegir entre un campo de texto (`` <Text /> ``) y una imagen (`` <Image /> ``) renderizados en la página de inicio:
*src/pages/index.astro*

```text
---import Image from '../components/Image.astro';import Text from '../components/Text.astro';
const response = await fetch('https://graphql.datocms.com/', {  method: 'POST',  headers: {    'Content-Type': 'application/json',    Accept: 'application/json',    Authorization: `Bearer ${import.meta.env.DATOCMS_API_KEY}`,  },  body: JSON.stringify({    query: `query Homepage {          home {            title            content {              ... on ImageRecord {                _modelApiKey               image{                url               }              }              ... on TextRecord {                _modelApiKey                text(markdown: true)              }            }          }        }      `,  }),});
const json = await response.json();const data = json.data.home;---
<h1>{data.title}</h1>{  data.content.map((item: any) => {    switch (item._modelApiKey) {      case 'image':        return <Image item={item} />;      case 'text':        return <Text item={item} />;      default:        return null;    }  })}
```

## Publicando tu sitio <a id="publicando-tu-sitio"></a>
[Sección titulada «Publicando tu sitio»](#publicando-tu-sitio)

Para desplegar tu sitio web, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones de tu proveedor de alojamiento preferido.
## Publicar ante cambios de contenido en DatoCMS <a id="publicar-ante-cambios-de-contenido-en-datocms"></a>
[Sección titulada «Publicar ante cambios de contenido en DatoCMS»](#publicar-ante-cambios-de-contenido-en-datocms)

Si tu proyecto está utilizando el modo estático predeterminado de Astro, deberás configurar un webhook para desencadenar una nueva compilación cuando cambie tu contenido. Si estás utilizando Netlify o Vercel como tu proveedor de alojamiento, puedes utilizar su función de webhook para activar una nueva compilación cuando modifiques contenido en DatoCMS.
### Netlify <a id="netlify"></a>
[Sección titulada «Netlify»](#netlify)

Para configurar un webhook en Netlify:
1. Ve al panel de control de tu sitio y haz clic en **Build & deploy**.
2. En la pestaña **Continuous Deployment**, busca la sección **Build hooks** y haz clic en **Add build hook**.
3. Proporciona un nombre para tu webhook y selecciona la rama en la que deseas desencadenar la compilación. Haz clic en **Save** y copia la URL generada.

### Vercel <a id="vercel"></a>
[Sección titulada «Vercel»](#vercel)

Para configurar un webhook en Vercel:
1. Ve al panel de control de tu proyecto y haz clic en **Settings**.
2. En la pestaña **Git**, busca la sección **Deploy Hooks**.
3. Proporciona un nombre para tu webhook y la rama en la que deseas activar la compilación. Haz clic en **Add** y copia la URL generada.

### Añadiendo un webhook a DatoCMS <a id="añadiendo-un-webhook-a-datocms"></a>
[Sección titulada «Añadiendo un webhook a DatoCMS»](#añadiendo-un-webhook-a-datocms)

En el panel de administración de tu proyecto en DatoCMS, navega a la pestaña **Settings** y haz clic en **Webhooks**. Haz clic en el ícono más para crear un nuevo webhook y asígnale un nombre. En el campo URL, pega la URL generada por tu servicio de alojamiento preferido. Como Trigger, selecciona la opción que mejor se adapte a tus necesidades. (Por ejemplo: compilar cada vez que se publique un nuevo registro).
## Proyecto inicial <a id="proyecto-inicial"></a>
[Sección titulada «Proyecto inicial»](#proyecto-inicial)

También puedes consultar el [Astro Starter Kit](https://www.datocms.com/marketplace/starters/astro-starter-kit) en el marketplace de DatoCMS para aprender cómo crear un sitio con Astro y DatoCMS.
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