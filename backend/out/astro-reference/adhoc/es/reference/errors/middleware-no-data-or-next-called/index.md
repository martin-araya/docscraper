---
title: The middleware didn't return a Response. | Docs
source_url: https://docs.astro.build/es/reference/errors/middleware-no-data-or-next-called
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.362267Z'
content_hash: 23c7d4405953877787af0df25588430facd58a426f4dbc6975b158f2bca97dcb
breadcrumbs: []
parent: null
order: 103
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.362267+00:00'
---

# The middleware didn't return a Response. <a id="_top"></a>

>
> **MiddlewareNoDataOrNextCalled**: Asegúrate de que tu middleware retorna un objeto `Response`, ya sea directamente o devolviendo el `Response` obtenido al llamar a la función `next`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se produce un error cuando el middleware no devuelve ningún dato ni llama a la función `next`.
Por ejemplo:
```ts
import {defineMiddleware} from "astro:middleware";export const onRequest = defineMiddleware((context, _) => {  // no regresa nada o llama `next  context.locals.someData = false;});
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