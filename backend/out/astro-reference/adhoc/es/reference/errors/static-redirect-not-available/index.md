---
title: Astro.redirect no está disponible en modo estático. | Docs
source_url: https://docs.astro.build/es/reference/errors/static-redirect-not-available
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:56.275715Z'
content_hash: 5d68a21647b715074b114ede49536c96baa060ef3de2582eb34e1c8a61d07594
breadcrumbs: []
parent: null
order: 144
license: null
source_type: file
extracted_at: '2026-11-30T21:39:56.275715+00:00'
---

# Astro.redirect no está disponible en modo estático. <a id="_top"></a>

>
> **StaticRedirectNotAvailable**: Redirects are only available when using `` output: 'server' `` or `` output: 'hybrid' ``. Update your Astro config if you need SSR features.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La función `Astro.redirect` solo está disponible cuando [el renderizado en el servidor](/es/guides/on-demand-rendering/) está habilitada.
Para redirigir en un sitio web estático, se puede usar el [atributo meta de actualización](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/meta). Ciertos hosts también proporcionan redireccionamientos basados en configuración (por ejemplo, [redireccionamientos de Netlify](https://docs.netlify.com/routing/redirects/)).
**Ver también:**
- [Habilitando SSR en tu proyecto](/es/guides/on-demand-rendering/)
- [Astro.redirect (EN)](/es/reference/api-reference/#redirect)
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