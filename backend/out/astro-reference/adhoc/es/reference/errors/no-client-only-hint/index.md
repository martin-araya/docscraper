---
title: Missing hint on client:only directive. | Docs
source_url: https://docs.astro.build/es/reference/errors/no-client-only-hint
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.993104Z'
content_hash: 4192ee675f5edbfbb11a37dff62df6fe68b42ad16a94b6b4211e17cbd3d40575
breadcrumbs: []
parent: null
order: 116
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.993104+00:00'
---

# Missing hint on client:only directive. <a id="_top"></a>

>
> **NoClientOnlyHint**: No se puede renderizar el `COMPONENT_NAME`. Al usar la estrategia de hidratación `client:only`, Astro necesita una pista para usar el renderizador correcto.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Los componentes `client:only` no se ejecutan en el servidor, por lo que Astro no sabe (y no puede adivinar) qué renderizador usar y requiere una pista. Como tal:
```text
  <SomeReactComponent client:only="react" />
```

**Ver también:**
- [`client:only`](/es/reference/directives-reference/#clientonly)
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