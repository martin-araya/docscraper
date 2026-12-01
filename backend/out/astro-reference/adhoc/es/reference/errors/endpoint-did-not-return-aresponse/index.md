---
title: The endpoint did not return a Response. | Docs
source_url: https://docs.astro.build/es/reference/errors/endpoint-did-not-return-aresponse
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:08.372704Z'
content_hash: 4301817b41c3e0bac36bb1845618c881fe799b6f7c5ccef120b55b66798b41fe
breadcrumbs: []
parent: null
order: 47
license: null
source_type: file
extracted_at: '2026-11-30T21:40:08.372704+00:00'
---

# The endpoint did not return a Response. <a id="_top"></a>

>
> **EndpointDidNotReturnAResponse**: Un endpoint debe devolver un `Response` o un `Promise` que se resuelve con un `Response`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Lanzado cuando un endpoint no devuelve nada o devuelve un objeto que no es un objeto `Response`.
Un endpoint debe devolver un `Response` o un `Promise` que se resuelve con un `Response`. Por ejemplo:
```ts
import type { APIContext } from 'astro';
export async function GET({ request, url, cookies }: APIContext): Promise<Response> {    return Response.json({        success: true,        result: '¡Datos de un Enpoint de Astro!'    })}
```
Error Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)