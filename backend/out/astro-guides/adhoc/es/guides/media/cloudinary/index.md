---
title: Cloudinary & Astro | Docs
source_url: https://docs.astro.build/es/guides/media/cloudinary
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.923115Z'
content_hash: 0bf717eac3ed36ad354ea3150613bc0c1711b6aa682b878f26696416a04dd00d
breadcrumbs: []
parent: null
order: 132
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.923115+00:00'
---

# Cloudinary & Astro <a id="_top"></a>

[Cloudinary](https://cloudinary.com) es una plataforma de imágenes y vídeos y un Gestor de Activos Digitales (DAM) headless que te permite alojar activos y entregarlos desde su red de distribución de contenido (CDN).
Al entregar desde Cloudinary, adicionalmente obtienes acceso a su API de Transformación, dándote la capacidad de editar tus activos con herramientas como eliminación de fondo, recorte y redimensionamiento dinámico, e IA generativa.
## Usando Cloudinary en Astro <a id="usando-cloudinary-en-astro"></a>
[Sección titulada «Usando Cloudinary en Astro»](#usando-cloudinary-en-astro)

Cloudinary soporta una amplia variedad de SDKs que pueden ser utilizados dependiendo de tu entorno Astro.
El [SDK de Cloudinary para Astro](https://astro.cloudinary.dev/) proporciona componentes nativos de Astro, incluyendo componentes de imagen, vídeo y carga, así como un cargador de contenido que puede ser utilizado con las colecciones de contenido de Astro.
Alternativamente, tanto el [SDK de Node.js](https://cloudinary.com/documentation/node_integration) como el [SDK de JavaScript](https://cloudinary.com/documentation/javascript_integration) de Cloudinary pueden ser utilizados para generar URLs para tus imágenes. El SDK de Node.js puede adicionalmente realizar peticiones a la API de Cloudinary, incluyendo la carga de activos, solicitud de recursos y análisis de contenido.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

- Un proyecto Astro existente
- Una cuenta de Cloudinary

## Instalando Astro Cloudinary <a id="instalando-astro-cloudinary"></a>
[Sección titulada «Instalando Astro Cloudinary»](#instalando-astro-cloudinary)

Instala el SDK de Cloudinary para Astro ejecutando el comando apropiado para tu gestor de paquetes:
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
npm install astro-cloudinary
```

*Ventana de terminal*

```shell
pnpm add astro-cloudinary
```

*Ventana de terminal*

```shell
yarn add astro-cloudinary
```

## Configurando tu cuenta <a id="configurando-tu-cuenta"></a>
[Sección titulada «Configurando tu cuenta»](#configurando-tu-cuenta)

Crea un nuevo archivo `.env` en la raíz de tu proyecto y añade tus credenciales de Cloudinary:
*.env*

```shell
PUBLIC_CLOUDINARY_CLOUD_NAME="<Tu Nombre de Nube>"
// Solo necesario si usas CldUploadWidget o cldAssetsLoaderPUBLIC_CLOUDINARY_API_KEY="<Tu Clave API>"CLOUDINARY_API_SECRET="<Tu Secreto API>"
```

## Usando imágenes de Cloudinary <a id="usando-imágenes-de-cloudinary"></a>
[Sección titulada «Usando imágenes de Cloudinary»](#usando-imágenes-de-cloudinary)

Añade imágenes en componentes `.astro` pasando datos de imagen (por ejemplo, `src`, `width`, `alt`) al componente `<CldImage>`. Esto optimizará automáticamente tu imagen y te dará acceso a la API de Transformaciones.
*Component.astro*

```jsx
---import { CldImage } from 'astro-cloudinary';---<CldImage  src="<ID Público>"  width="<Ancho>"  height="<Alto>"  alt="<Descripción>"/>
```

Consulta la [documentación de `<CldImage>` de Cloudinary](https://astro.cloudinary.dev/cldimage/basic-usage) para más información.
## Usando vídeos de Cloudinary <a id="usando-vídeos-de-cloudinary"></a>
[Sección titulada «Usando vídeos de Cloudinary»](#usando-vídeos-de-cloudinary)

Para añadir vídeo a tus componentes `.astro`, añade el `<CldVideoPlayer>` y pasa las propiedades apropiadas. Este componente optimizará e incrustará automáticamente tu vídeo usando el [Reproductor de Vídeo de Cloudinary](https://cloudinary.com/documentation/cloudinary_video_player).
*Component.astro*

```jsx
---import { CldVideoPlayer } from 'astro-cloudinary';---<CldVideoPlayer  src="<ID Público>"  width="<Ancho>"  height="<Alto>"/>
```

Consulta la [documentación de `<CldVideoPlayer>` de Cloudinary](https://astro.cloudinary.dev/cldvideoplayer/basic-usage) para más información.
## Habilitando cargas de Cloudinary <a id="habilitando-cargas-de-cloudinary"></a>
[Sección titulada «Habilitando cargas de Cloudinary»](#habilitando-cargas-de-cloudinary)

Para habilitar la carga de archivos en la interfaz de tu sitio web o aplicación, añade el `<CldUploadWidget>` que incrustará el [Widget de Carga de Cloudinary](https://cloudinary.com/documentation/upload_widget).
El siguiente ejemplo crea un widget para permitir cargas sin firmar pasando un [Preset de Carga](https://cloudinary.com/documentation/upload_presets) sin firmar:
*Component.astro*

```jsx
---import { CldUploadWidget } from 'astro-cloudinary';---<CldUploadWidget uploadPreset="<Preset de Carga>">  <button>Cargar</button></CldUploadWidget>
```

Para cargas firmadas, puedes encontrar [una guía y ejemplo](https://astro.cloudinary.dev/clduploadwidget/signed-uploads) en la documentación de Astro Cloudinary.
Consulta la [documentación de `<CldUploadWidget>` de Cloudinary](https://astro.cloudinary.dev/clduploadwidget/basic-usage) para más información.
## Cargador de contenido de Cloudinary <a id="cargador-de-contenido-de-cloudinary"></a>
[Sección titulada «Cargador de contenido de Cloudinary»](#cargador-de-contenido-de-cloudinary)

El SDK de Cloudinary para Astro proporciona el cargador de contenido `cldAssetsLoader` para cargar activos de Cloudinary para colecciones de contenido.
Para cargar una colección de imágenes o vídeos, establece `` loader: cldAssetsLoader ({}) `` con una `folder`, si es necesario:
*content.config.ts*

```jsx
import { defineCollection } from 'astro:content';import { cldAssetsLoader } from 'astro-cloudinary/loaders';
export const collections = {  assets: defineCollection({    loader: cldAssetsLoader({      folder: '<Carpeta>' // Opcional, sin ella carga el directorio raíz    })  }),}
```

Luego puedes usar las [funciones de consulta `getCollection()` o `getEntry()` (EN)](/es/guides/content-collections/#querying-build-time-collections) para seleccionar una o varias imágenes o vídeos de tu colección.
Consulta la [documentación de `cldAssetsLoader` de Cloudinary](https://astro.cloudinary.dev/cldassetsloader/basic-usage) para más información.
## Generando URLs de imágenes de Cloudinary <a id="generando-urls-de-imágenes-de-cloudinary"></a>
[Sección titulada «Generando URLs de imágenes de Cloudinary»](#generando-urls-de-imágenes-de-cloudinary)

El SDK de Cloudinary para Astro proporciona un ayudante `getCldOgImageUrl()` para generar y usar URLs para tus imágenes. Usa esto cuando necesites una URL en lugar de un componente para mostrar tu imagen.
Un uso común para una URL es para una imagen Open Graph en etiquetas `<meta>` para tarjetas de redes sociales. Este ayudante, como los componentes, te proporciona acceso a las transformaciones de Cloudinary para crear tarjetas sociales dinámicas y únicas para cualquiera de tus páginas.
El siguiente ejemplo muestra las etiquetas `<meta>` necesarias para una tarjeta de redes sociales, usando `getCldOgImageUrl()` para generar una imagen Open Graph:
*Layout.astro*

```jsx
---import { getCldOgImageUrl } from 'astro-cloudinary/helpers';const ogImageUrl = getCldOgImageUrl({ src: '<ID Público>' });---<meta property="og:image" content={ogImageUrl} /><meta property="og:image:secure_url" content={ogImageUrl} /><meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" /><meta property="twitter:title" content="<Título de Twitter>" /><meta property="twitter:card" content="summary_large_image" /><meta property="twitter:image" content={ogImageUrl} />
```

Encuentra [Plantillas de Tarjetas de Redes Sociales de Cloudinary](https://astro.cloudinary.dev/templates/social-media-cards) en la documentación de Cloudinary.
Consulta la [documentación de `getCldOgImageUrl()` de Cloudinary](https://astro.cloudinary.dev/getcldogimageurl/basic-usage) para más información.
## Usando Cloudinary en Node.js <a id="usando-cloudinary-en-nodejs"></a>
[Sección titulada «Usando Cloudinary en Node.js»](#usando-cloudinary-en-nodejs)

Para una gestión de activos más compleja, carga o análisis, puedes usar el SDK de Node.js de Cloudinary cuando trabajas en un entorno Node.js de Astro.
Instala el SDK de Node.js de Cloudinary ejecutando el comando apropiado para tu gestor de paquetes:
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
npm install cloudinary
```

*Ventana de terminal*

```shell
pnpm add cloudinary
```

*Ventana de terminal*

```shell
yarn add cloudinary
```

Añade las siguientes variables de entorno en tu archivo `.env`:
*.env*

```shell
PUBLIC_CLOUDINARY_CLOUD_NAME="<Tu Nombre de Nube>"PUBLIC_CLOUDINARY_API_KEY="<Tu Clave API>"CLOUDINARY_API_SECRET="<Tu Secreto API>"
```

Configura tu cuenta con una nueva instancia de Cloudinary añadiendo el siguiente código entre las vallas de tu componente Astro:
*Component.astro*

```js
---import { v2 as cloudinary } from "cloudinary";
cloudinary.config({  cloud_name: import.meta.env.PUBLIC_CLOUDINARY_CLOUD_NAME,  api_key: import.meta.env.PUBLIC_CLOUDINARY_API_KEY,  api_secret: import.meta.env.CLOUDINARY_API_SECRET,});---
```

Esto te dará acceso a todas las APIs de Cloudinary para permitirte interactuar con tus imágenes, vídeos y otros archivos soportados.
*Component.astro*

```js
await cloudinary.uploader.upload('./path/to/file');
```

Aprende cómo [cargar archivos usando el SDK de Node.js de Cloudinary con Formularios de Astro](https://www.youtube.com/watch?v=DQUYMyT2MTM).
## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [SDK de Cloudinary para Astro](https://astro.cloudinary.dev/)
- [SDK de Node.js de Cloudinary](https://cloudinary.com/documentation/node_integration)
- [Usando Cloudinary con Astro (YouTube)](https://www.youtube.com/playlist?list=PL8dVGjLA2oMqnpf2tShn1exf5GkSWuu5-)
- [Ejemplos de Código Usando el SDK de Cloudinary para Astro (GitHub)](https://github.com/cloudinary-community/cloudinary-examples/tree/main/examples/astro-cloudinary)

## Más guías de DAM

- 
- 
	
			![](/logos/cloudinary.svg)

### [
				Cloudinary
			](/es/guides/media/cloudinary/)
- 
- 
		
	
			![](/logos/imagekit.svg)

### [
				ImageKit
			](/es/guides/media/imagekit/)
- 
- 
		
	
			![](/logos/mux.svg)

### [
				Mux
			](/es/guides/media/mux/)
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