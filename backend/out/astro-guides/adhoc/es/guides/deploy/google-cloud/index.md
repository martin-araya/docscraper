---
title: Despliega tu sitio Astro en Google Cloud | Docs
source_url: https://docs.astro.build/es/guides/deploy/google-cloud
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.304138Z'
content_hash: e37b0f39c51274162375abb2e556c21ce1f50bf7e2c48e41c1b53f9d5bb3a136
breadcrumbs: []
parent: null
order: 83
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.304138+00:00'
---

# Despliega tu sitio Astro en Google Cloud <a id="_top"></a>

[Google Cloud](https://cloud.google.com/) es una plataforma de alojamiento de aplicaciones web con todas las funciones que se puede utilizar para desplegar un sitio Astro.
## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

### Cloud Storage (solo estático) <a id="cloud-storage-solo-estático"></a>
[Sección titulada «Cloud Storage (solo estático)»](#cloud-storage-solo-estático)

1. [Crea un nuevo proyecto de GCP](https://console.cloud.google.com/projectcreate), o selecciona uno que ya tengas.
2. Crea un nuevo bucket en [Cloud Storage](https://cloud.google.com/storage).
3. Asígnale un nombre y ajusta las otras configuraciones requeridas.
4. Sube tu carpeta `dist` allí o súbela usando [Cloud Build](https://cloud.google.com/build).
5. Habilita el acceso público agregando un nuevo permiso a `allUsers` llamado `` Storage Object Viewer ``.
6. Edita la configuración del sitio web y agrega `index.html` como punto de entrada y `404.html` como página de error.

### Cloud Run (SSR y estático) <a id="cloud-run-ssr-y-estático"></a>
[Sección titulada «Cloud Run (SSR y estático)»](#cloud-run-ssr-y-estático)

Cloud Run es una plataforma serverless que te permite ejecutar un contenedor sin tener que gestionar ninguna infraestructura. Se puede utilizar para desplegar tanto sitios estáticos como SSR.
#### Prepara el Servicio <a id="prepara-el-servicio"></a>
[Sección titulada «Prepara el Servicio»](#prepara-el-servicio)

1. [Crea un nuevo proyecto de GCP](https://console.cloud.google.com/projectcreate), o selecciona uno que ya tengas.
2. Asegúrate de que la [API de Cloud Run](https://console.cloud.google.com/apis/library/run.googleapis.com) esté habilitada.
3. Crea un nuevo servicio.

#### Crea el Dockerfile y Construye el Contenedor <a id="crea-el-dockerfile-y-construye-el-contenedor"></a>
[Sección titulada «Crea el Dockerfile y Construye el Contenedor»](#crea-el-dockerfile-y-construye-el-contenedor)

Antes de que puedas desplegar tu sitio Astro en Cloud Run, necesitas crear un Dockerfile que se utilizará para construir el contenedor. Encuentra más información sobre [cómo usar Docker con Astro](/es/recipes/docker/#creando-un-dockerfile) en nuestra sección de recetas.
Una vez que el Dockerfile esté creado, constrúyelo como una imagen y súbela a Google Cloud. Hay algunas formas de lograr esto:
**Construir localmente usando Docker**:
Usa el comando `` docker build `` para construir la imagen, `` docker tag `` para asignarle una etiqueta, y luego `` docker push `` para subirla a un registro. En el caso de Google Cloud, [`` Artifact Registry ``](https://cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling) es la opción más sencilla, pero también puedes usar [Docker Hub](https://hub.docker.com/).
*Ventana de terminal*

```bash
# construye tu contenedordocker build .
docker tag SOURCE_IMAGE HOSTNAME/PROJECT-ID/TARGET-IMAGE:TAG
# Sube tu imagen a un registrodocker push HOSTNAME/PROJECT-ID/IMAGE:TAG
```

Cambia los siguientes valores en los comandos anteriores para que coincidan con tu proyecto:
- `SOURCE_IMAGE`: el nombre de la imagen local o el ID de la imagen.
- `HOSTNAME`: el host del registro (`gcr.io`, `eu.gcr.io`, `asia.gcr.io`, `us.gcr.io`, `docker.io`).
- `PROJECT`: el ID de tu proyecto de Google Cloud.
- `TARGET-IMAGE`: el nombre de la imagen cuando se almacena en el registro.
- `TAG` es la versión asociada con la imagen.

[Lee más en la documentación de Google Cloud.](https://cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling)
**Usando otra herramienta**:
Puedes usar una herramienta de CI/CD que soporte Docker, como [GitHub Actions](https://github.com/marketplace/actions/push-to-gcr-github-action).
**Construir usando [Cloud Build](https://cloud.google.com/build)**:
En lugar de construir el Dockerfile localmente, puedes indicarle a Google Cloud que construya la imagen de forma remota. Consulta la [documentación de Google Cloud Build aquí](https://cloud.google.com/build/docs/build-push-docker-image).
#### Desplegar el contenedor <a id="desplegar-el-contenedor"></a>
[Sección titulada «Desplegar el contenedor»](#desplegar-el-contenedor)

El despliegue se puede manejar manualmente en tu terminal [usando `gcloud`](https://cloud.google.com/run/docs/deploying#service) o automáticamente usando [Cloud Build](https://cloud.google.com/build) o cualquier otro sistema de CI/CD.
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