---
title: El adaptador no soporta la salida del servidor. | Docs
source_url: https://docs.astro.build/es/reference/errors/adapter-support-output-mismatch
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:58.405512Z'
content_hash: 664bb4ddd62ad42503d589143bca65095cabb05c1675c789ac81d2c5a2fdb1b5
breadcrumbs: []
parent: null
order: 18
license: null
source_type: file
extracted_at: '2026-11-30T21:39:58.405512+00:00'
---

# El adaptador no soporta la salida del servidor. <a id="_top"></a>

>
> **AdapterSupportOutputMismatch**: The `ADAPTER_NAME` adapter is configured to output a static website, but the project contains server-rendered pages. Please install and configure the appropriate server adapter for your final deployment.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El adaptador configurado actualmente no admite la renderización en el servidor, la cual es requerida para la configuración actual del proyecto.
Dependiendo de tu adaptador, puede haber un punto de entrada diferente para la renderización en el servidor. Por ejemplo, el adaptador `@astrojs/vercel` tiene el punto de entrada `@astrojs/vercel/static` para la renderización estática y `@astrojs/vercel/serverless` para la renderización en el servidor.
**Ver también:**
- [Renderizado en el lado del servidor](/es/guides/on-demand-rendering/)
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