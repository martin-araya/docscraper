---
title: Despliega tu sitio Astro en AWS con SST | Docs
source_url: https://docs.astro.build/es/guides/deploy/aws-via-sst
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:34.772817Z'
content_hash: 28d1068c1ab47a95613e6d093e292ec1595b4223c173e59991c132c134750572
breadcrumbs: []
parent: null
order: 67
license: null
source_type: file
extracted_at: '2026-11-30T21:39:34.772817+00:00'
---

# Despliega tu sitio Astro en AWS con SST <a id="_top"></a>

Puedes desplegar un sitio Astro en AWS usando [SST](https://sst.dev), un framework de código abierto para desplegar aplicaciones full-stack modernas con soporte para SSG y SSR.
También puedes usar componentes adicionales de SST como cron jobs, Buckets, Queues, etc., manteniendo la seguridad de tipos.
## Inicio rápido <a id="inicio-rápido"></a>
[Sección titulada «Inicio rápido»](#inicio-rápido)

1. Crea un proyecto de Astro.
2. Ejecuta `` npx sst@latest init ``.
3. Debería detectar que estás usando Astro y pedirte confirmación.
4. Una vez que estés listo para el despliegue, puedes ejecutar `` npx sst deploy --stage production ``.

También puedes leer [el tutorial completo de Astro en AWS con SST](https://sst.dev/docs/start/aws/astro) que te guiará a través de los pasos.
### Componentes de SST <a id="componentes-de-sst"></a>
[Sección titulada «Componentes de SST»](#componentes-de-sst)

Para usar cualquier [componente adicional de SST](https://sst.dev/docs/), agrégalo a `sst.config.ts`.
*sst.config.ts*

```ts
const bucket = new sst.aws.Bucket("MyBucket", {  access: "public",});new sst.aws.Astro("MyWeb", {  link: [bucket],});
```

Y luego accede a ellos en tu archivo `.astro`.
```text
---import { Resource } from "sst"console.log(Resource.MyBucket.name)---
```

Consulta la [documentación de SST sobre vinculación de recursos](https://sst.dev/docs/linking) para obtener más información.
Si tienes alguna pregunta, puedes [preguntar en el Discord de SST](https://discord.gg/sst).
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