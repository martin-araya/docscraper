---
title: Valor no válido devuelto por getStaticPaths. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-get-static-paths-return
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:57.176090Z'
content_hash: 3044f2a161dc2bb42cd97c9da2acd0357bee34d60f508279305065ef6bd2b674
breadcrumbs: []
parent: null
order: 84
license: null
source_type: file
extracted_at: '2026-11-30T21:39:57.176090+00:00'
---

# Valor no válido devuelto por getStaticPaths. <a id="_top"></a>

>
> **InvalidGetStaticPathsReturn**: Invalid type returned by `getStaticPaths()`. Expected an `array`, got `RETURN_TYPE`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El valor retornado por `getStaticPaths` debe ser un lista de objetos.
*pages/blog/\[id\].astro*

```ts
export async function getStaticPaths() {  return [ // <-- Arreglo    { params: { slug: 'blog' } },    { params: { slug: 'about' } }  ];}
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