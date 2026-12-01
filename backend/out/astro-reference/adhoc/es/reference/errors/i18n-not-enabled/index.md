---
title: i18n no está habilitado. | Docs
source_url: https://docs.astro.build/es/reference/errors/i18n-not-enabled
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:58.589043Z'
content_hash: 0b61084b296839bf5b58dd4cf0e7ed61fd86bb950c936602ede9401f32c4b63c
breadcrumbs: []
parent: null
order: 71
license: null
source_type: file
extracted_at: '2026-11-30T21:39:58.589043+00:00'
---

# i18n no está habilitado. <a id="_top"></a>

>
> **i18nNotEnabled**: The `astro:i18n` module cannot be used without enabling `i18n` in your Astro config.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El módulo `astro:i18n` no se puede utilizar sin habilitar i18n en la configuración de Astro. Para habilitar i18n, agregue un idioma predeterminado y una lista de idiomas admitidos a su configuración de Astro:
```js
import { defineConfig } from 'astro';
export default defineConfig({ i18n: {   defaultLocale: 'en',   locales: ['en', 'fr'],  },})
```

Para mayor información sobre el soporte de internacionalización en Astro, consulta nuestra [Guía de Internacionalización (EN)](/es/guides/internationalization/).
**Ver también:**
- [Internacionalización (EN)](/es/guides/internationalization/)
- [Referencia de configuración `i18n` (EN)](/es/reference/configuration-reference/#i18n)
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