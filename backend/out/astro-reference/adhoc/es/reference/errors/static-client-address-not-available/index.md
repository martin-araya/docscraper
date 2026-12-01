---
title: Astro.clientAddress no está disponible en modo estático. | Docs
source_url: https://docs.astro.build/es/reference/errors/static-client-address-not-available
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.389302Z'
content_hash: 4168872ecb4db96c8cb62c22b7046ded5fe7f22bbcf6ee71b34a655b73c75bd5
breadcrumbs: []
parent: null
order: 143
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.389302+00:00'
---

# Astro.clientAddress no está disponible en modo estático. <a id="_top"></a>

>
> **StaticClientAddressNotAvailable**: `Astro.clientAddress` is only available on pages that are server-rendered.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La propiedad `Astro.clientAddress` solo está disponible cuando [el renderizado en el servidor](/es/guides/on-demand-rendering/) está habilitada.
Para obtener la dirección IP del usuario en modo estático, se pueden usar diferentes API como [Ipify](https://www.ipify.org/) en un [script del lado del cliente](/es/guides/client-side-scripts/) o puede ser posible obtener la IP del usuario utilizando una función serverless alojada en tu proveedor de alojamiento.
**Ver también:**
- [Habilitando SSR en tu proyecto](/es/guides/on-demand-rendering/)
- [`Astro.clientAddress` (EN)](/es/reference/api-reference/#clientaddress)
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