---
title: Despliega tu sitio de Astro en GitLab Pages | Docs
source_url: https://docs.astro.build/es/guides/deploy/gitlab
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.389973Z'
content_hash: 4c16536722ff01cacff34e6d00d229f75abf44309e8cee035e120ccba92ad650
breadcrumbs: []
parent: null
order: 82
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.389973+00:00'
---

# Despliega tu sitio de Astro en GitLab Pages <a id="_top"></a>

Puedes usar [GitLab Pages](https://docs.gitlab.com/ee/user/project/pages/) para alojar un sitio de Astro para tus proyectos, grupos o cuenta de usuario de [GitLab](https://about.gitlab.com/).
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar un sitio de Astro en GitLab Pages utilizando GitLab CI/CD para compilar y desplegar tu sitio automáticamente. Para hacer esto, tu código fuente debe estar alojado en GitLab y necesitas hacer los siguientes cambios en tu proyecto de Astro:
1. Configura las opciones [`site` (EN)](/es/reference/configuration-reference/#site) y [`base` (EN)](/es/reference/configuration-reference/#base) en `astro.config.mjs`.

`site`
El valor para `site` debe ser uno de los siguientes:

Para las instancias autogestionadas de GitLab, reemplaza `gitlab.io` con el dominio de Pages de tu instancia.
`base`
Puede que se requiera un valor para `base` para que Astro trate el nombre de tu repositorio (p. ej. `/my-repo`) como la raíz de tu sitio web.

El valor para `base` debe ser el nombre de tu repositorio comenzando con una barra diagonal, por ejemplo `/my-blog`. Esto es para que Astro entienda que la raíz de tu sitio web es `/my-repo`, en lugar del predeterminado `/`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  site: 'https://<username>.gitlab.io',  base: '/<my-repo>',  outDir: 'public',  publicDir: 'static',});
```

  - La siguiente URL basada en tu nombre de usuario: `https://<username>.gitlab.io`
  - La siguiente URL basada en el nombre de tu grupo: `https://<groupname>.gitlab.io`
  - Tu dominio personalizado si lo tienes configurado en los ajustes de tu proyecto de GitLab: `https://example.com`
2. Renombra el directorio `public/` a `static/`.
3. Configura `` outDir: 'public' `` en `astro.config.mjs`. Esta configuración le indica a Astro que coloque el resultado de la compilación estática en una carpeta llamada `public`, que es la carpeta requerida por GitLab Pages para exponer los archivos.
Si estabas usando el [directorio `public/`](/es/basics/project-structure/#public) como fuente de archivos estáticos en tu proyecto de Astro, renómbralo y usa ese nuevo nombre de carpeta en `astro.config.mjs` como el valor de `publicDir`.
Por ejemplo, aquí tienes la configuración correcta en `astro.config.mjs` cuando el directorio `public/` se renombra a `static/`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  outDir: 'public',  publicDir: 'static',});
```
4. Cambia la carpeta de salida en `.gitignore`. En nuestro ejemplo necesitamos cambiar `dist/` a `public/`:

*.gitignore*

```diff
# salida de compilacióndist/public/
```
5. Crea un archivo llamado `.gitlab-ci.yml` en la raíz de tu proyecto con el contenido a continuación. Esto compilará y desplegará tu sitio cada vez que realices cambios en tu contenido:

*.gitlab-ci.yml*

```yaml
pages:  # La imagen de Docker que se usará para compilar tu aplicación  image: node:lts
  before_script:    - npm ci
  script:    # Especifica aquí los pasos necesarios para compilar tu aplicación    - npm run build
  artifacts:    paths:      # La carpeta que contiene los archivos compilados que se publicarán.      # Esta debe llamarse "public".      - public
  only:    # Desencadena una nueva compilación y despliegue solo    # cuando se hace un push a la(s) rama(s) a continuación    - main
```
6. Haz un commit con tus cambios y súbelos a GitLab.
7. En GitLab, ve al menú **Deploy** de tu repositorio y selecciona **Pages**. Aquí verás la URL completa de tu sitio web de GitLab Pages. Para asegurarte de que estás usando el formato de URL `https://username.gitlab.io/my-repo`, desmarca la opción **Use unique domain** en esta página.

¡Tu sitio ya debería estar publicado! Cuando subas cambios al repositorio de tu proyecto de Astro, el pipeline de CI/CD de GitLab los desplegará automáticamente por ti.
## Más guías de implementación

- 
- 
	
			![](/logos/aws.svg)

### [
				AWS
			](/es/guides/deploy/aws/)
- 
- 
		
	
			![](/logos/flightcontrol.svg)

### [
				AWS via Flightcontrol
			](/es/guides/deploy/aws-via-flightcontrol/)
- 
- 
		
	
			![](/logos/sst.svg)

### [
				AWS via SST
			](/es/guides/deploy/aws-via-sst/)
- 
- 
		
	
			![](/logos/azion.svg)

### [
				Azion
			](/es/guides/deploy/azion/)
- 
- 
		
	
			![](/logos/buddy.svg)

### [
				Buddy
			](/es/guides/deploy/buddy/)
- 
- 
		
	
			![](/logos/cleavr.svg)

### [
				Cleavr
			](/es/guides/deploy/cleavr/)
- 
- 
		
	
			![](/logos/clever-cloud.svg)

### [
				Clever Cloud
			](/es/guides/deploy/clever-cloud/)
- 
- 
		
	
			![](/logos/cloudflare-pages.svg)

### [
				Cloudflare
			](/es/guides/deploy/cloudflare/)
- 
- 
		
	
			![](/logos/cloudray.svg)

### [
				CloudRay
			](/es/guides/deploy/cloudray/)
- 
- 
		
	
			![](/logos/deno.svg)

### [
				Deno Deploy
			](/es/guides/deploy/deno/)
- 
- 
		
	
			![](/logos/deployhq.svg)

### [
				DeployHQ
			](/es/guides/deploy/deployhq/)
- 
- 
		
	
			![](/logos/edgeone-pages.svg)

### [
				EdgeOne Pages
			](/es/guides/deploy/edgeone-pages/)
- 
- 
		
	
			![](/logos/firebase.svg)

### [
				Firebase
			](/es/guides/deploy/firebase/)
- 
- 
		
	
			![](/logos/fleek.svg)

### [
				Fleek
			](/es/guides/deploy/fleek/)
- 
- 
		
	
			![](/logos/flyio.svg)

### [
				Fly.io
			](/es/guides/deploy/flyio/)
- 
- 
		
	
			![](/logos/github.svg)

### [
				GitHub Pages
			](/es/guides/deploy/github/)
- 
- 
		
	
			![](/logos/gitlab.svg)

### [
				GitLab Pages
			](/es/guides/deploy/gitlab/)
- 
- 
		
	
			![](/logos/google-cloud.svg)

### [
				Google Cloud
			](/es/guides/deploy/google-cloud/)
- 
- 
		
	
			![](/logos/heroku.svg)

### [
				Heroku
			](/es/guides/deploy/heroku/)
- 
- 
		
	
			![](/logos/hostinger.svg)

### [
				Hostinger
			](/es/guides/deploy/hostinger/)
- 
- 
		
	
			![](/logos/ishosting.svg)

### [
				is\*hosting
			](/es/guides/deploy/ishosting/)
- 
- 
		
	
			![](/logos/microsoft-azure.svg)

### [
				Microsoft Azure
			](/es/guides/deploy/microsoft-azure/)
- 
- 
		
	
			![](/logos/netlify.svg)

### [
				Netlify
			](/es/guides/deploy/netlify/)
- 
- 
		
	
			![](/logos/prisma.svg)

### [
				Prisma Compute
			](/es/guides/deploy/prisma-compute/)
- 
- 
		
	
			![](/logos/railway.svg)

### [
				Railway
			](/es/guides/deploy/railway/)
- 
- 
		
	
			![](/logos/render.svg)

### [
				Render
			](/es/guides/deploy/render/)
- 
- 
		
	
			![](/logos/seenode.svg)

### [
				Seenode
			](/es/guides/deploy/seenode/)
- 
- 
		
	
			![](/logos/sevalla.svg)

### [
				Sevalla
			](/es/guides/deploy/sevalla/)
- 
- 
		
	
			![](/logos/stormkit.svg)

### [
				Stormkit
			](/es/guides/deploy/stormkit/)
- 
- 
		
	
			![](/logos/surge.svg)

### [
				Surge
			](/es/guides/deploy/surge/)
- 
- 
		
	
			![](/logos/vercel.svg)

### [
				Vercel
			](/es/guides/deploy/vercel/)
- 
- 
		
	
			![](/logos/wix.svg)

### [
				Wix
			](/es/guides/deploy/wix/)
- 
- 
		
	
			![](/logos/zeabur.svg)

### [
				Zeabur
			](/es/guides/deploy/zeabur/)
- 
- 
		
	
			![](/logos/zephyr.svg)

### [
				Zephyr Cloud
			](/es/guides/deploy/zephyr/)
- 
- 
		
	
			![](/logos/zerops.svg)

### [
				Zerops
			](/es/guides/deploy/zerops/)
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