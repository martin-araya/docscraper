---
title: Valor no válido devuelto por parte de una ruta getStaticPaths. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-get-static-path-param
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:08.717572Z'
content_hash: 678b9fa2198fc247c2bd5b55fea5f02a1f6b747e8d2fcbcb05ae7a3d21e86275
breadcrumbs: []
parent: null
order: 82
license: null
source_type: file
extracted_at: '2026-11-30T21:40:08.717572+00:00'
---

# Valor no válido devuelto por parte de una ruta getStaticPaths. <a id="_top"></a>

>
> **InvalidGetStaticPathParam**: Invalid `params` value returned by a route from `getStaticPaths()`. Expected an `object`, got `PARAM_TYPE`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La propiedad `params` retornado por `getStaticPaths` (en una lista de objetos) también debe ser un objeto.
*pages/blog/\[id\].astro*

```text
---export async function getStaticPaths() {  return [    { params: { slug: 'blog' } },    { params: { slug: 'about' } }  ];}---
```

**Ver también:**
- [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths)
- [`params` (EN)](/es/reference/api-reference/#params)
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