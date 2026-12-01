---
title: Referencia de la API de variables de entorno | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-env
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.086165Z'
content_hash: 2c00c569d55f6d1d59823741e3a2c45ee0b2951705cdfa6e24011a8e3f9ca710
breadcrumbs: []
parent: null
order: 181
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.086165+00:00'
---

# Referencia de la API de variables de entorno <a id="_top"></a>


	**Agregado en:**
	`astro@5.0.0`
La API `astro:env` te permite configurar un esquema seguro para las variables de entorno que hayas establecido. Esto te permite indicar si deben estar disponibles en el servidor o en el cliente, y definir su tipo de datos y propiedades adicionales. Para ver ejemplos e instrucciones de uso, [consulta la guía de `astro:env`](/es/guides/environment-variables/#variables-de-entorno-con-seguridad-de-tipos).
## Importaciones desde `astro:env` <a id="importaciones-desde-astroenv"></a>
[Sección titulada «Importaciones desde astro:env»](#importaciones-desde-astroenv)

```js
import {  getSecret, } from 'astro:env/server';
```

### `getSecret()` <a id="getsecret"></a>
[Sección titulada «getSecret()»](#getsecret)


	**Agregado en:**
	`astro@5.0.0`
La función auxiliar `getSecret()` permite recuperar el valor bruto de una variable de entorno mediante su clave.
Por ejemplo, puedes recuperar un valor booleano como una cadena de texto:
```js
import {  FEATURE_FLAG, // boolean  getSecret} from 'astro:env/server'
getSecret('FEATURE_FLAG') // string | undefined
```

Esto también puede ser útil para obtener un secreto no definido en tu esquema, por ejemplo, uno que dependa de datos dinámicos de una base de datos o API.
Si necesitas recuperar variables de entorno mediante programación, te recomendamos utilizar `getSecret()` en lugar de `process.env` (o equivalente). Dado que su implementación la proporciona tu adaptador, no tendrás que actualizar todas tus llamadas si cambias de adaptador. El valor predeterminado es `process.env` en dev y build.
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