---
title: Falta la propiedad params en la ruta getStaticPaths. | Docs
source_url: https://docs.astro.build/es/reference/errors/get-static-paths-expected-params
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:59.315353Z'
content_hash: 5caff0a96a2f2460d65c4240157131ce73bb8f7bd31189f0b666261e2bd64073
breadcrumbs: []
parent: null
order: 66
license: null
source_type: file
extracted_at: '2026-11-30T21:39:59.315353+00:00'
---

# Falta la propiedad params en la ruta getStaticPaths. <a id="_top"></a>

>
> **GetStaticPathsExpectedParams**: Missing or empty required `params` property on `getStaticPaths()` route.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Cada ruta especificada por `getStaticPaths` requiere una propiedad `params` que especifique los parámetros de ruta necesarios para que coincidan con la ruta.
Por ejemplo, el siguiente código:
*pages/blog/\[id\].astro*

```text
---export async function getStaticPaths() {  return [    { params: { id: '1' } }  ];}---
```

Creará la siguiente ruta: `site.com/blog/1`.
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