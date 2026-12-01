---
title: The middleware returned something that is not a Response object. | Docs
source_url: https://docs.astro.build/es/reference/errors/middleware-not-aresponse
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:08.782189Z'
content_hash: c321e23bf6153da2174483981c9e11acfa3a2ddda0d52fc52bb4141fd3032dd8
breadcrumbs: []
parent: null
order: 104
license: null
source_type: file
extracted_at: '2026-11-30T21:40:08.782189+00:00'
---

# The middleware returned something that is not a Response object. <a id="_top"></a>

>
> **MiddlewareNotAResponse**: Cualquier dato devuelto por el middleware debe ser un objeto `Response` válido.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se produce un error en el modo de desarrollo cuando el middleware devuelve algo que no es un objeto `Response`.
Por ejemplo:
```ts
import {defineMiddleware} from "astro:middleware";export const onRequest = defineMiddleware(() => {  return "string"});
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