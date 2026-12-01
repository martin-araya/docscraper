---
title: Configurando opciones experimentales | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:55.116183Z'
content_hash: 3e5a2780f899848617fe1077ebc0b270b71c29769abe545ca929eed9589fae7a
breadcrumbs: []
parent: null
order: 160
license: null
source_type: file
extracted_at: '2026-11-30T21:39:55.116183+00:00'
---

# Configurando opciones experimentales <a id="_top"></a>

Las funcionalidades experimentales solo estarán disponibles después de activar la opción correspondiente en el archivo de configuración de Astro.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({    experimental: {        // Habilitar las opciones experimentales        // para probar nuevas caracteristicas en desarrollo    },});
```

Astro ofrece opciones experimentales que permiten a los usuarios acceder anticipadamente a nuevas funcionalidades, para que puedan probarlas y brindar retroalimentación.
Estas opciones permiten a los usuarios participar en el desarrollo de funcionalidades reportando errores y compartiendo sus opiniones. Dichas funcionalidades no garantizan estabilidad y pueden incluir cambios incompatibles incluso en pequeños lanzamientos de `patch` mientras se encuentran en desarrollo activo.
Recomendamos [actualizar Astro](/es/upgrade-astro/#actualizar-a-la-%C3%BAltima-versi%C3%B3n) frecuentemente, y mantenerse al tanto con las notas de lanzamiento en el [changelog de Astro](https://github.com/withastro/astro/blob/main/packages/astro/CHANGELOG.md) las cuales le informarán de cualquier cambio necesario en el código de su proyecto. La documentación de las funcionalidades experimentales siempre se actualizará únicamente para la versión actualmente lanzada.
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)