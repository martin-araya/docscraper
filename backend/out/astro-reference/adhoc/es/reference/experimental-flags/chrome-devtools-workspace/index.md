---
title: Espacio de trabajo experimental de Chrome DevTools | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/chrome-devtools-workspace
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.617074Z'
content_hash: 4b43fd42047730ffaa99bc1ad03c079446fbf2ec707130a81a242659919f007b
breadcrumbs: []
parent: null
order: 161
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.617074+00:00'
---

# Espacio de trabajo experimental de Chrome DevTools <a id="_top"></a>

**Tipo:** `boolean`  

**Predeterminado:** `false`

	**Agregado en:**
	`astro@5.13.0`
	
	

Habilita la [integración experimental del espacio de trabajo de Chrome DevTools](https://developer.chrome.com/docs/devtools/workspaces) para el servidor de desarrollo de Astro.
Esta función te permite editar archivos directamente en Chrome DevTools y hacer que esos cambios se reflejen en tu sistema de archivos local a través de una carpeta de espacio de trabajo conectada. Esto es útil para realizar modificaciones como ajustar valores de CSS sin salir de la pestaña del navegador.
Con esta función habilitada, ejecutar `` astro dev `` configurará automáticamente un espacio de trabajo de Chrome DevTools para tu proyecto. Luego, tu proyecto aparecerá como una [fuente de espacio de trabajo disponible que puedes conectar](#conectar-tu-proyecto). A partir de ahí, los cambios que realices en el panel “Sources” se guardarán automáticamente en el código fuente de tu proyecto.
Para habilitar esta función, añade la opción experimental `chromeDevtoolsWorkspace` a tu configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  experimental: {    chromeDevtoolsWorkspace: true,  },});
```

## Conectar tu proyecto <a id="conectar-tu-proyecto"></a>
[Sección titulada «Conectar tu proyecto»](#conectar-tu-proyecto)

Astro creará el archivo de configuración necesario para soportar los espacios de trabajo de Chrome DevTools. Sin embargo, tu proyecto también debe estar [conectado como una fuente](https://developer.chrome.com/docs/devtools/workspaces#manual-connection) para habilitar el guardado de archivos.
1. [Inicia el servidor de desarrollo de Astro](/es/develop-and-build/#iniciar-el-servidor-de-desarrollo-astro) con el comando de CLI apropiado para tu gestor de paquetes.
2. Navega a la vista previa de tu sitio (p. ej. `http://localhost:4321/`) en Chrome y abre DevTools.
3. En la pestaña **Sources** \> **Workspaces**, encontrarás la carpeta de tu proyecto de Astro. Haz clic en **Connect** para añadir tu directorio como un espacio de trabajo.

Consulta la [documentación sobre espacios de trabajo de Chrome DevTools](https://developer.chrome.com/docs/devtools/workspaces#connect) para obtener más información.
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