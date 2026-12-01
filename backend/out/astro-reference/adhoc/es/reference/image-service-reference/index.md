---
title: Image Service API | Docs
source_url: https://docs.astro.build/es/reference/image-service-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:11.507138Z'
content_hash: 3252ac76a8bd1353838ef009772b5184d4fb5d5ebfd2643500fe2d2f90f5aa43
breadcrumbs: []
parent: null
order: 170
license: null
source_type: file
extracted_at: '2026-11-30T21:40:11.507138+00:00'
---

# Image Service API <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
`astro:assets` was designed to make it easy for any image optimization service to build a service on top of Astro.
## What is an Image Service? <a id="what-is-an-image-service"></a>
[Section titled “What is an Image Service?”](#what-is-an-image-service)

Astro provides two types of image services: Local and External.
- **Local services** handle image transformations directly at build for static sites, or at runtime both in development mode and for on-demand rendering. These are often wrappers around libraries like Sharp, ImageMagick, or Squoosh. In dev mode and in production routes rendered on demand, local services use an API endpoint to do the transformation.
- **External services** point to URLs and can add support for services such as Cloudinary, ImageKit, Vercel, or any [RIAPI](https://github.com/riapi/riapi)-compliant server.

## Building using the Image Services API <a id="building-using-the-image-services-api"></a>
[Section titled “Building using the Image Services API”](#building-using-the-image-services-api)

Service definitions take the shape of an exported default object with various required methods (“hooks”).
External services provide a `getURL()` that points to the `src` of the output `<img>` tag.
Local services provide a `transform()` method to perform transformations on your image, and  `getURL()` and `parseURL()` methods to use an endpoint for dev mode and when rendered on demand.
Both types of services can provide `getHTMLAttributes()` to determine the other attributes of the output `<img>` and `validateOptions()` to validate and augment the passed options.
### External Services <a id="external-services"></a>
[Section titled “External Services”](#external-services)

An external service points to a remote URL to be used as the `src` attribute of the final `<img>` tag. This remote URL is responsible for downloading, transforming, and returning the image.
```ts
import type { ExternalImageService, ImageTransform, AstroConfig } from "astro";
const service: ExternalImageService = {  validateOptions(options: ImageTransform, imageConfig: AstroConfig['image'], logger) {    const serviceConfig = imageConfig.service.config;
    // Enforce the user set max width.    if (options.width && options.width > serviceConfig.maxWidth) {      logger.warn(`Image width ${options.width} exceeds max width ${serviceConfig.maxWidth}. Falling back to max width.`);      options.width = serviceConfig.maxWidth;    }
    return options;  },  getURL(options, imageConfig, logger) {    return `https://mysupercdn.com/${options.src}?q=${options.quality}&w=${options.width}&h=${options.height}`;  },  getHTMLAttributes(options, imageConfig, logger) {    const { src, format, quality, ...attributes } = options;    return {      ...attributes,      loading: options.loading ?? 'lazy',      decoding: options.decoding ?? 'async',    };  }};

export default service;
```

### Local Services <a id="local-services"></a>
[Section titled “Local Services”](#local-services)

To create your own local service, you can point to the [built-in endpoint](https://github.com/withastro/astro/blob/main/packages/astro/src/assets/endpoint/generic.ts) (`/_image`), or you can additionally create your own endpoint that can call the service’s methods.
```ts
import type { ImageTransform, LocalImageService, AstroConfig } from "astro";import { mySuperLibraryThatEncodesImages } from "@example/my-super-library";
const service: LocalImageService<AstroConfig["image"]> = {  getURL(options: ImageTransform, imageConfig, logger) {    const searchParams = new URLSearchParams();    searchParams.append('href', typeof options.src === "string" ? options.src : options.src.src);    options.width && searchParams.append('w', options.width.toString());    options.height && searchParams.append('h', options.height.toString());    options.quality && searchParams.append('q', options.quality.toString());    options.format && searchParams.append('f', options.format);    return `/my_custom_endpoint_that_transforms_images?${searchParams}`;    // Or use the built-in endpoint, which will call your parseURL and transform functions:    // return `/_image?${searchParams}`;  },  parseURL(url: URL, imageConfig, logger) {    const params = url.searchParams;    return {      src: params.get('href')!,      width: params.has('w') ? parseInt(params.get('w')!) : undefined,      height: params.has('h') ? parseInt(params.get('h')!) : undefined,      format: params.get('f'),      quality: params.get('q'),    };  },  async transform(inputBuffer: Uint8Array, options: { src: string, [key: string]: any }, imageConfig, logger) {    const { buffer } = await mySuperLibraryThatEncodesImages(options);    return {      data: buffer,      format: options.format,    };  },  getHTMLAttributes(options, imageConfig, logger) {    let targetWidth = options.width;    let targetHeight = options.height;    if (typeof options.src === "object") {      const aspectRatio = options.src.width / options.src.height;
      if (targetHeight && !targetWidth) {        targetWidth = Math.round(targetHeight * aspectRatio);      } else if (targetWidth && !targetHeight) {        targetHeight = Math.round(targetWidth / aspectRatio);      }    }
    const { src, width, height, format, quality, ...attributes } = options;
    return {      ...attributes,      width: targetWidth,      height: targetHeight,      loading: attributes.loading ?? 'lazy',      decoding: attributes.decoding ?? 'async',    };  },  propertiesToHash: ['src', 'width', 'height', 'format', 'quality'],};export default service;
```

At build time for static sites and pre-rendered routes, both `` <Image /> `` and `getImage(options)` call the `transform()` function. They pass options either through component attributes or an `options` argument, respectively. The transformed images will be built to a `dist/_astro` folder. Their file names will contain a hash of the properties passed to `propertiesToHash`. This property is optional and will default to `` ['src', 'width', 'height', 'format', 'quality'] ``. If your custom image service has more options that change the generated images, add these to the array.
In dev mode and when using an adapter to render on demand, Astro doesn’t know ahead of time which images need to be optimized. Astro uses a GET endpoint (by default, `/_image`) to process the images at runtime. `` <Image /> `` and `getImage()` pass their options to `getURL()`, which will return the endpoint URL. Then, the endpoint calls `parseURL()` and passes the resulting properties to `transform()`.
#### getConfiguredImageService & imageConfig <a id="getconfiguredimageservice--imageconfig"></a>
[Section titled “getConfiguredImageService & imageConfig”](#getconfiguredimageservice--imageconfig)

If you implement your own endpoint as an Astro endpoint, you can use [`getConfiguredImageService`](/en/reference/modules/astro-assets/#getconfiguredimageservice) and [`imageConfig`](/en/reference/modules/astro-assets/#imageconfig) to call your service’s `parseURL` and `transform` methods and provide the image config.
To access the image service config ([`image.service.config`](/en/reference/configuration-reference/#imageservice)), you can use `imageConfig.service.config`.
*src/api/my\_custom\_endpoint\_that\_transforms\_images.ts*

```ts
import type { APIRoute } from "astro";import { isLocalService } from "astro/assets";import { getConfiguredImageService, imageConfig } from "astro:assets";import * as mime from "mrmime";import { getImageBuffer } from "./my-custom-image-fetcher.js";
export const GET: APIRoute = async ({ request, logger }) => {  const imageService = await getConfiguredImageService();
  if (!isLocalService(imageService)) {    return new Response(      "This endpoint only works with a local image service.",      { status: 400 },    );  }
  const imageTransform = await imageService.parseURL(    new URL(request.url),    imageConfig,    logger,  );
  if (!imageTransform) {    return new Response("Invalid image URL.", { status: 400 });  }
  // ... fetch the image from imageTransform.src and store it in inputBuffer  const inputBuffer = await getImageBuffer(imageTransform.src);  const { data, format } = await imageService.transform(    inputBuffer,    imageTransform,    imageConfig,    logger,  );  return new Response(new Uint8Array(data), {    status: 200,    headers: {      "Content-Type": mime.lookup(format) || "",    },  });};
```

[See the built-in endpoint](https://github.com/withastro/astro/blob/main/packages/astro/src/assets/endpoint/generic.ts) for a full example.
## Hooks <a id="hooks"></a>
[Section titled “Hooks”](#hooks)

### `getURL()` <a id="geturl"></a>
[Section titled “getURL()”](#geturl)

**Type:** `` (options: ImageTransform, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => string | Promise<string> ``

	**Agregado en:**
	`astro@2.1.0`
	
	

**Required for local and external services**
For local services, this hook returns the URL of the endpoint that generates your image (for on-demand rendering and in dev mode). It is unused during build. The local endpoint that `getURL()` points to may call both `parseURL()` and `transform()`.
For external services, this hook returns the final URL of the image.
For both types of services, `options` are the properties passed by the user as attributes of the `` <Image /> `` component or as options to `getImage()`. This hook also receives the image configuration and, since Astro v7.3.0, a logger.
### `parseURL()` <a id="parseurl"></a>
[Section titled “parseURL()”](#parseurl)

**Type:** `` (url: URL, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => { src: string, [key: string]: any } | undefined | Promise<{ src: string, [key: string]: any }> | Promise<undefined> ``

	**Agregado en:**
	`astro@2.1.0`
	
	

**Required for local services only; unavailable for external services**
This hook parses the generated URLs by `getURL()` back into an object with the different properties to be used by `transform`. This receives three parameters: the URL to parse, the image configuration and, since Astro v7.3.0, a logger.
This hook is used only for on-demand rendering and in development mode. It is unused during build.
### `transform()` <a id="transform"></a>
[Section titled “transform()”](#transform)

**Type:** `` (inputBuffer: Uint8Array, options: { src: string, [key: string]: any }, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => Promise<{ data: Uint8Array; format: ImageOutputFormat }> ``

	**Agregado en:**
	`astro@2.1.0`
	
	

**Required for local services only; unavailable for external services**
This hook transforms and returns the image and is called during the build to create the final asset files. This receives four parameters: the input image, an options object, the image configuration and, since Astro v7.3.0, a logger.
You must return a `format` to ensure that the proper MIME type is served to users for on-demand rendering and development mode:
```ts
import type { LocalImageService } from 'astro';
const service: LocalImageService = {  // ...  async transform(inputBuffer, transform, imageConfig, logger) {    logger.warn(`Could not optimize "${transform.src}". Passing it through unchanged.`);    return { data: inputBuffer, format: 'png' };  },};
```

### `getHTMLAttributes()` <a id="gethtmlattributes"></a>
[Section titled “getHTMLAttributes()”](#gethtmlattributes)

**Type:** `` (options: ImageTransform, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => Record<string, any> | Promise<Record<string, any>> ``

	**Agregado en:**
	`astro@2.1.0`
	
	

**Optional for both local and external services**
This hook returns all additional attributes used to render the image as HTML, based on the parameters passed by the user (`options`). It also receives the image configuration and, since Astro v7.3.0, a logger.
### `getSrcSet()` <a id="getsrcset"></a>
[Section titled “getSrcSet()”](#getsrcset)

**Type:** `` (options: ImageTransform, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => UnresolvedSrcSetValue[] | Promise<UnresolvedSrcSetValue[]> ``

	**Agregado en:**
	`astro@3.3.0`
	
	

**Optional for both local and external services.**
This hook generates multiple variants of the specified image, for example, to generate a `srcset` attribute on an `<img>` or `<picture>`’s `source`. This receives three parameters: an options object, the image configuration and, since Astro v7.3.0, a logger.
This hook returns an array of objects with the following properties:
```ts
export type UnresolvedSrcSetValue = {  transform: ImageTransform;  descriptor?: string;  attributes?: Record<string, any>;};
```

### `validateOptions()` <a id="validateoptions"></a>
[Section titled “validateOptions()”](#validateoptions)

**Type:** `` (options: ImageTransform, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => ImageTransform | Promise<ImageTransform> ``

	**Agregado en:**
	`astro@2.1.4`
	
	

**Optional for both local and external services**
This hook allows you to validate and augment the options passed by the user. This is useful for setting default options, or telling the user that a parameter is required. It also receives the image configuration and, since Astro v7.3.0, a logger you can use to warn the user about invalid options.
[See how `validateOptions()` is used in Astro built-in services](https://github.com/withastro/astro/blob/0ab6bad7dffd413c975ab00e545f8bc150f6a92f/packages/astro/src/assets/services/service.ts#L124).
### `getRemoteSize()` <a id="getremotesize"></a>
[Section titled “getRemoteSize()”](#getremotesize)

**Type:** `` (url: string, imageConfig: AstroConfig[‘image’], logger: AstroRuntimeLogger) => Omit<ImageMetadata, ‘src’ | ‘fsPath’> | Promise<Omit<ImageMetadata, ‘src’ | ‘fsPath’>> ``

	**Agregado en:**
	`astro@6.0.0`
	
	

**Optional for both local and external services**
This hook allows you to extend the behavior of [`inferRemoteSize()`](/en/reference/modules/astro-assets/#inferremotesize). This is useful for reducing network traffic by caching images, or when you can predict image information from the image URL. This receives three parameters: the image URL, the image configuration and, since Astro v7.3.0, a logger.
## User configuration <a id="user-configuration"></a>
[Section titled “User configuration”](#user-configuration)

Configure the image service to use in `astro.config.mjs`. The config takes the following form:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  image: {    service: {      entrypoint: "your-entrypoint", // 'astro/assets/services/sharp' | string,      config: {        // ... service-specific config. Optional.      }    }  },});
```

## Typing custom image service props <a id="typing-custom-image-service-props"></a>
[Section titled “Typing custom image service props”](#typing-custom-image-service-props)


	**Agregado en:**
	`astro@5.16.6`
If your image service supports additional props in Astro’s `<Image>` component, `<Picture>` component, or the `getImage()` function, you can add types for these by extending the `Astro.CustomImageProps` interface.
For example, to add a custom `blur` prop that your image service supports:
```ts
declare namespace Astro {  interface CustomImageProps {    /** Apply a Gaussian blur with this radius to the image. */    blur?: number;  }}
```

You can expose these types to users by making your image service an [Astro integration](/en/reference/integrations-reference/) and using the [`injectTypes()`](/en/reference/integrations-reference/#injecttypes-option) helper.
Then, users will be able to get autocomplete and type safety for your custom props:
```text
<Image blur="yes" src={myPhoto}  />//     ^^^^^^^^^^//     Type 'string' is not assignable to type 'number | undefined'.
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