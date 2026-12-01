---
title: No se pueden establecer a la vez las densidades y los anchos. | Docs
source_url: https://docs.astro.build/es/reference/errors/incompatible-descriptor-options
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:55.917966Z'
content_hash: b5d02b9a889acfb5fcc250a1a72abd9d9d1f81ccfb6e86f081205d6d021ef2b3
breadcrumbs: []
parent: null
order: 74
license: null
source_type: file
extracted_at: '2026-11-30T21:39:55.917966+00:00'
---

# No se pueden establecer a la vez las densidades y los anchos. <a id="_top"></a>

>
> **IncompatibleDescriptorOptions**: Only one of `densities` or `widths` can be specified. In most cases, you’ll probably want to use only `widths` if you require specific widths.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Solo se puede especificar uno de `densities` o `widths`. Estos atributos se utilizan para construir un atributo `srcset`, el cual no puede contener tanto descriptores `x` como `w` al mismo tiempo.
**Ver también:**
- [Imágenes](/es/guides/images/)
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