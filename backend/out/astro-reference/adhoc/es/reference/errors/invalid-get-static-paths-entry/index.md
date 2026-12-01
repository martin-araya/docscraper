---
title: Entrada no válida en el valor de retorno de getStaticPaths. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-get-static-paths-entry
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.351644Z'
content_hash: fb25e0836c99a5ff6feaea1a74b32291e256cb00d492d36e61cb65baf52b94d5
breadcrumbs: []
parent: null
order: 83
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.351644+00:00'
---

# Entrada no válida en el valor de retorno de getStaticPaths. <a id="_top"></a>

>
> **InvalidGetStaticPathsEntry**: Invalid entry returned by `getStaticPaths()`. Expected an object, got `ENTRY_TYPE`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El valor de `getStaticPaths` debe ser un arreglo de objetos. En la mayoría de los casos, este error ocurre porque se retornó una lista de arreglos. Usar [`.flatMap()`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Array/flatMap) o una llamada a [`.flat()`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Array/flat) puede ser útil.
*pages/blog/\[id\].astro*

```ts
export async function getStaticPaths() {  return [ // <-- Arreglo    { params: { slug: 'blog' } }, // <-- Objeto    { params: { slug: 'about' } }  ];}
```

**Ver también:**
- [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths)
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