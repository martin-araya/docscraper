---
title: Alojamiento de imágenes y vídeos con Astro | Docs
source_url: https://docs.astro.build/es/guides/media
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.076889Z'
content_hash: 539fb2052df74e5aeeb3d76860b3a1668f6ba6eedc3072051f1f7eea830df939
breadcrumbs: []
parent: null
order: 131
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.076889+00:00'
---

# Alojamiento de imágenes y vídeos con Astro <a id="_top"></a>

Sigue una de nuestras guías para integrar imágenes y vídeos desde un servicio multimedia alojado.
## Guías multimedia alojadas <a id="guías-multimedia-alojadas"></a>
[Sección titulada «Guías multimedia alojadas»](#guías-multimedia-alojadas)

- 
- 
	
			![](/logos/cloudinary.svg)

### [
				Cloudinary
			](/es/guides/media/cloudinary/)
- 
- 
		
	
			![](/logos/imagekit.svg)

### [
				ImageKit
			](/es/guides/media/imagekit/)
- 
- 
		
	
			![](/logos/mux.svg)

### [
				Mux
			](/es/guides/media/mux/)

## ¿Por qué utilizar medios alojados? <a id="por-qué-utilizar-medios-alojados"></a>
[Sección titulada «¿Por qué utilizar medios alojados?»](#por-qué-utilizar-medios-alojados)

Los servicios de alojamiento multimedia ayudan a particulares, equipos y organizaciones a almacenar, gestionar, optimizar y distribuir sus recursos de imagen y vídeo mediante APIs dedicadas desde una ubicación central.
Esta centralización puede resultar útil, sobre todo cuando se utiliza una única fuente de información fiable para los activos entre varias propiedades web o móviles. Esto es importante si formas parte de una organización en la que varios equipos necesitan utilizar los mismos recursos, o si estás integrando el sistema con otros sistemas de contenido, como un PIM (gestor de información de productos), para vincular tus recursos a los productos.
Los servicios de alojamiento de imágenes pueden transformar y optimizar tus imágenes, ofreciendo automáticamente versiones optimizadas a tus visitantes. Estas [imágenes remotas](/es/guides/images/#im%C3%A1genes-remotas) se pueden utilizar en los componentes integrados de Astro `` <Image /> `` y `` <Picture /> ``, y están disponibles para todos los tipos de archivo de tu proyecto, incluidos Markdown, MDX y los componentes del framework de UI.
Los servicios de alojamiento de vídeo como [Mux (EN)](/es/guides/media/mux/) pueden ofrecer una distribución de vídeo bajo demanda y en directo de alto rendimiento, junto con reproductores de vídeo personalizables, lo que aporta importantes ventajas en cuanto a fiabilidad y escalabilidad frente a la gestión de contenido local. Se encargan de la transcodificación, la compresión y la transformación del vídeo para ofrecer una experiencia de usuario fluida. Una plataforma como Mux también puede incluir análisis de datos para ayudarte a comprender la interacción de tus usuarios.
## ¿Qué sistemas de alojamiento multimedia funcionan bien con Astro? <a id="qué-sistemas-de-alojamiento-multimedia-funcionan-bien-con-astro"></a>
[Sección titulada «¿Qué sistemas de alojamiento multimedia funcionan bien con Astro?»](#qué-sistemas-de-alojamiento-multimedia-funcionan-bien-con-astro)

Al igual que cuando se utiliza un CMS, te interesará recurrir a servicios alojados que te permitan recuperar tus recursos e interactuar con ellos a través de una API o un SDK. Algunos servicios pueden incluir, además, componentes nativos de Astro para mostrar tus imágenes o vídeos.
## ¿Puedo utilizar Astro sin un sistema de alojamiento multimedia? <a id="puedo-utilizar-astro-sin-un-sistema-de-alojamiento-multimedia"></a>
[Sección titulada «¿Puedo utilizar Astro sin un sistema de alojamiento multimedia?»](#puedo-utilizar-astro-sin-un-sistema-de-alojamiento-multimedia)

¡Sí! Astro ofrece funciones integradas para [almacenar imágenes](/es/guides/images/#d%C3%B3nde-guardar-las-im%C3%A1genes), incluida la posibilidad de hacer referencia a imágenes remotas.
Sin embargo, Astro no admite vídeo de forma nativa, por lo que recomendamos elegir un servicio como [Mux (EN)](/es/guides/media/mux/) para gestionar las necesidades de optimización y transmisión de contenidos de vídeo.
Recipes
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)