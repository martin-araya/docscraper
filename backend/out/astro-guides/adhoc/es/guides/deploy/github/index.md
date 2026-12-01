---
title: Despliega tu proyecto de Astro en GitHub Pages | Docs
source_url: https://docs.astro.build/es/guides/deploy/github
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.514651Z'
content_hash: 5de6a77487c5dbee45ce0f0a84bd02aec1bb4c1ab0cd3ae14971b780f9089ca4
breadcrumbs: []
parent: null
order: 81
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.514651+00:00'
---

# Despliega tu proyecto de Astro en GitHub Pages <a id="_top"></a>

Puedes usar [GitHub Pages](https://pages.github.com/) para alojar un sitio web de Astro estático y prerenderizado directamente desde un repositorio en [GitHub.com](https://github.com/) usando [GitHub Actions](https://github.com/features/actions).
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Astro mantiene la [acción oficial de Astro para GitHub para desplegar tu proyecto en GitHub Pages](https://github.com/withastro/action) con muy poca configuración, y es la forma recomendada de desplegar en GitHub Pages.
Sigue las instrucciones a continuación para usar la GitHub Action y desplegar tu proyecto de Astro en GitHub Pages. Esto creará un sitio web desde tu repositorio en una URL de GitHub (por ejemplo, `https://<usuario>.github.io/<mi-repo>`). Una vez desplegado, puedes opcionalmente [configurar un dominio personalizado](#cambia-tu-url-de-github-por-un-dominio-personalizado) para desplegar tu sitio de GitHub Pages en tu dominio preferido (por ejemplo, `https://example.com`).
1. Crea un nuevo archivo en tu proyecto en `.github/workflows/deploy.yml` y pega el siguiente YAML.

La acción de Astro puede configurarse con entradas opcionales. Puedes proporcionarlas descomentando la línea `with:` y la entrada que deseas usar.
Si tu sitio requiere variables de entorno públicas, descomenta la línea `env:` y agrégalas allí. (Consulta [la documentación de GitHub sobre cómo configurar secretos](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/store-information-in-variables#creating-configuration-variables-for-a-repository) para agregar variables de entorno privadas).

*deploy.yml*

```yaml
name: Deploy to GitHub Pages
on:  # Activa el flujo de trabajo cada vez que hagas push a la rama `main`  # Usando un nombre de rama diferente? Reemplaza `main` con el nombre de tu rama  push:    branches: [ main ]  # Te permite ejecutar este flujo de trabajo manualmente desde la pestaña Acciones en GitHub.  workflow_dispatch:
# Permite que este trabajo clone el repositorio y cree un despliegue de páginapermissions:  contents: read  pages: write  id-token: write
jobs:  build:    runs-on: ubuntu-latest    steps:      - name: Checkout your repository using git        uses: actions/checkout@v7      - name: Install, build, and upload your site        uses: withastro/action@v6        # with:          # path: . # La ubicación raíz de tu proyecto de Astro dentro del repositorio. (opcional)          # node-version: 24 # La versión específica de Node que debería usarse para construir tu sitio. Por defecto es 24. (opcional)          # package-manager: pnpm@latest # El gestor de paquetes de Node que debería usarse para instalar dependencias y construir tu sitio. Detectado automáticamente basado en tu lockfile. (opcional)          # build-cmd: pnpm run build # El comando para compilar tu sitio. Por defecto ejecuta el script/tarea build del paquete. (opcional)        # env:          # PUBLIC_POKEAPI: 'https://pokeapi.co/api/v2' # Usa comillas simples para el valor de la variable. (opcional)
  deploy:    needs: build    runs-on: ubuntu-latest    environment:      name: github-pages      url: ${{ steps.deployment.outputs.page_url }}    steps:      - name: Deploy to GitHub Pages        id: deployment        uses: actions/deploy-pages@v5
```
2. En el archivo de configuración de Astro, establece [`site` (EN)](/es/reference/configuration-reference/#site) con la URL de GitHub de tu sitio desplegado.

El valor de `site` debe ser uno de los siguientes:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'
export default defineConfig({  site: 'https://astronaut.github.io',})
```

  - El siguiente URL basado en el nombre de tu usuario: `https://<username>.github.io`
  - El URL autogenerado aleatorio para una [página privada de una organización de GitHub](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/changing-the-visibility-of-your-github-pages-site): `https://<random-string>.pages.github.io/`
3. En `astro.config.mjs`, configura un valor para [`base` (EN)](/es/reference/configuration-reference/#base) (generalmente requerido).
GitHub Pages publicará tu sitio web en una dirección que depende tanto de tu nombre de usuario como del nombre de tu repositorio (por ejemplo, `https://<usuario>.github.io/<mi-repo>/`). Establece un valor para `base` que especifique el repositorio de tu sitio web, para que Astro entienda que la raíz de tu sitio es `/mi-repo` en lugar del `/` predeterminado. Puedes omitir esto si el nombre de tu repositorio coincide con el patrón especial `<usuario>.github.io` (por ejemplo, `https://github.com/usuario/usuario.github.io/`).
Configura `base` como el nombre del repositorio comenzando con una barra diagonal (por ejemplo, `/mi-repo`):

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'
export default defineConfig({  site: 'https://astronaut.github.io',  base: '/mi-repo',})
```
4. En GitHub, ve a la pestaña **Settings** de tu repositorio y busca la sección **Pages** dentro de la configuración.
5. Elige **GitHub Actions** como la **fuente** de tu sitio.

Cuando hagas push de cambios en el repositorio de tu proyecto de Astro, la GitHub Action los desplegará automáticamente en tu URL de GitHub.
## Cambia tu URL de GitHub por un dominio personalizado <a id="cambia-tu-url-de-github-por-un-dominio-personalizado"></a>
[Sección titulada «Cambia tu URL de GitHub por un dominio personalizado»](#cambia-tu-url-de-github-por-un-dominio-personalizado)

Una vez que tu proyecto de Astro esté [desplegado en GitHub Pages en una URL de GitHub](#c%C3%B3mo-desplegar) siguiendo las instrucciones anteriores, puedes configurar un dominio personalizado. Esto significa que los usuarios podrán visitar tu sitio en tu dominio personalizado `https://example.com` en lugar de `https://<usuario>.github.io`.
1. [Configura el DNS en tu proveedor de dominio](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site#configuring-a-subdomain).
2. Añade un archivo `./public/CNAME` a tu proyecto.
Crea el siguiente archivo en tu carpeta `public/` con una sola línea de texto que especifique tu dominio personalizado:

Esto desplegará tu sitio en tu dominio personalizado en lugar de `usuario.github.io`.

*public/CNAME*

```js
sub.example.com
```
3. En tu configuración de Astro, actualiza el valor de `site` con tu dominio personalizado. No establezcas un valor para `base`, y elimínalo si existe:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'
export default defineConfig({  site: 'https://example.com',  base: '/mi-repo'})
```
4. Si es necesario, actualiza todos los enlaces internos de tus páginas para eliminar el prefijo `base`:

```text
<a href="/mi-repo/acerca">Acerca</a>
```

## Ejemplos <a id="ejemplos"></a>
[Sección titulada «Ejemplos»](#ejemplos)

- [Plantilla de inicio para despliegue en GitHub Pages](https://github.com/hkbertoson/github-pages)
- [Starlight Flexoki Theme (sitio en producción)](https://delucis.github.io/starlight-theme-flexoki/)
- [Expressive Code Color Chips (sitio en producción)](https://delucis.github.io/expressive-code-color-chips/)
- [Starlight Markdown Blocks (sitio en producción)](https://delucis.github.io/starlight-markdown-blocks/)

```plaintext
```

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