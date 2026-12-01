---
title: envPrefix entra en conflicto con variables de entorno secretas. | Docs
source_url: https://docs.astro.build/es/reference/errors/env-prefix-conflicts-with-secret
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.108242Z'
content_hash: 9fe6f9384239df6748265e52ff8900d89fcb236fa2327506c096e0c9359f3519
breadcrumbs: []
parent: null
order: 50
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.108242+00:00'
---

# envPrefix entra en conflicto con variables de entorno secretas. <a id="_top"></a>

>
> **EnvPrefixConflictsWithSecret**: The following environment variables are declared with `` access: "secret" `` in `env.schema`, but their names match a prefix in `vite.envPrefix`, which would expose them in client-side bundles:  
  
CONFLICTS.MAP((C) =\\ \>`` - ${C ``).join(‘  
’)\}  
  
Either remove the conflicting prefixes from `vite.envPrefix`, or rename these variables to use a prefix not in `vite.envPrefix`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La configuración de `vite.envPrefix` incluye prefijos que coinciden con variables de entorno declaradas con `` access: "secret" `` en `env.schema`.
Esto haría que Vite expusiera esos valores secretos en los bundles de JavaScript del lado cliente, saltándose la protección de `` access: "secret" ``.
Para solucionarlo, puedes:
- Eliminar los prefijos en conflicto de `vite.envPrefix`, o
- Renombrar tus variables de entorno secretas para usar un prefijo que no esté en `vite.envPrefix`.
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