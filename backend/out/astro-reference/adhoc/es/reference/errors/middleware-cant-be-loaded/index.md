---
title: Can't load the middleware. | Docs
source_url: https://docs.astro.build/es/reference/errors/middleware-cant-be-loaded
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:53.258939Z'
content_hash: 1d31be3858783b96883016b5cb71303c449e3865df5e89f57e19c35367df393a
breadcrumbs: []
parent: null
order: 102
license: null
source_type: file
extracted_at: '2026-11-30T21:39:53.258939+00:00'
---

# Can't load the middleware. <a id="_top"></a>

>
> **MiddlewareCantBeLoaded**: Un error desconocido fue lanzado al cargar tu middleware.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Lanzado en modo desarrollo cuando el middleware lanza un error al intentar cargarlo.
Por ejemplo:
```ts
import {defineMiddleware} from "astro:middleware";throw new Error("Error lanzado al cargar el middleware.")export const onRequest = defineMiddleware(() => {  return "string"});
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