---
title: Astro.locals is not serializable | Docs
source_url: https://docs.astro.build/es/reference/errors/locals-not-serializable
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:10.100854Z'
content_hash: 7a0634b8ae1ee2d6f7e3896bd4f47212e8585725d2fe3d27a8c0d14ec16a5f68
breadcrumbs: []
parent: null
order: 95
license: null
source_type: file
extracted_at: '2026-11-30T21:40:10.100854+00:00'
---

# Astro.locals is not serializable <a id="_top"></a>

>
> **LocalsNotSerializable**: La información almacenada en `Astro.locals` para la ruta “`HREF`” no es serializable. Asegúrate de almacenar solo datos serializables. (E03034)

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se produce un error en el modo de desarrollo cuando un usuario intenta almacenar algo que no es serializable en `locals`.
Por ejemplo:
```ts
import {defineMiddleware} from "astro/middleware";export const onRequest = defineMiddleware((context, next) => {  context.locals = {    foo() {      alert("Hello world!")    }  };  return next();});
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