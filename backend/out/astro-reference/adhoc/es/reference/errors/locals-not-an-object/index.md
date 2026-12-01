---
title: Value assigned to locals is not accepted. | Docs
source_url: https://docs.astro.build/es/reference/errors/locals-not-an-object
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:02.958811Z'
content_hash: 0c413272221d2b91895a3f6884b2dee569fcf5993dc7319d954b899406cf3dcf
breadcrumbs: []
parent: null
order: 94
license: null
source_type: file
extracted_at: '2026-11-30T21:40:02.958811+00:00'
---

# Value assigned to locals is not accepted. <a id="_top"></a>

>
> **LocalsNotAnObject**: `locals` solo se puede asignar a un objeto. No se aceptan otros valores como números, strings, etc.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se produce un error cuando `locals` se sobrescribe con algo que no es un objeto
Por ejemplo:
```ts
import {defineMiddleware} from "astro:middleware";export const onRequest = defineMiddleware((context, next) => {  context.locals = 1541;  return next();});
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