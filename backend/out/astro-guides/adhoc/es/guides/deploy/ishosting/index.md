---
title: Despliega tu sitio de Astro en is*hosting | Docs
source_url: https://docs.astro.build/es/guides/deploy/ishosting
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.164434Z'
content_hash: 685c6d80a3a435d95a8e86df1182dd121cb0d43708509d6cac34e63e84744ac5
breadcrumbs: []
parent: null
order: 86
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.164434+00:00'
---

# Despliega tu sitio de Astro en is\*hosting <a id="_top"></a>

[is\*hosting](https://ishosting.com/) es un proveedor de alojamiento que ofrece VPS y servidores dedicados en más de 40 ubicaciones que puedes utilizar para alojar por tu cuenta un sitio de Astro estático o renderizado en el servidor (SSR).
Un VPS es adecuado cuando tu sitio de Astro utiliza SSR y necesita un servidor persistente, conexiones a bases de datos, tareas en segundo plano, tareas programadas (cron) o rutas de API.
## Requisitos previos <a id="requisitos-previos"></a>
[Sección titulada «Requisitos previos»](#requisitos-previos)

Para desplegar tu sitio de Astro en un VPS de is\*hosting, necesitarás:
- Un proyecto de Astro
- Un VPS de is\*hosting ejecutando Ubuntu con acceso SSH y privilegios de `root` o `sudo`
- Un nombre de dominio que apunte a tu VPS
- Una versión de Node.js que cumpla con los [requisitos mínimos de Astro](/es/install-and-setup/#prerrequisitos) instalada en tu VPS

## Configuración del proyecto <a id="configuración-del-proyecto"></a>
[Sección titulada «Configuración del proyecto»](#configuración-del-proyecto)

Tu proyecto de Astro se puede desplegar en un VPS de is\*hosting como un sitio estático o como un sitio renderizado bajo demanda.
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto de Astro es un sitio estático de forma predeterminada. No necesitas ninguna configuración adicional de Astro para desplegar un sitio estático en un VPS de is\*hosting.
### Adaptador para el renderizado bajo demanda <a id="adaptador-para-el-renderizado-bajo-demanda"></a>
[Sección titulada «Adaptador para el renderizado bajo demanda»](#adaptador-para-el-renderizado-bajo-demanda)

Para habilitar el renderizado bajo demanda en tu proyecto de Astro, agrega [el adaptador de Node.js (EN)](/es/guides/integrations-guide/node/) mediante el comando `` astro add ``. Esto instalará el adaptador y lo configurará en modo `standalone` en tu archivo `astro.config.mjs` en un solo paso.
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Ventana de terminal*

```shell
npx astro add node
```

*Ventana de terminal*

```shell
pnpm astro add node
```

*Ventana de terminal*

```shell
yarn astro add node
```

## Cómo desplegar <a id="cómo-desplegar"></a>
[Sección titulada «Cómo desplegar»](#cómo-desplegar)

Puedes desplegar tu sitio en un VPS de is\*hosting compilándolo en el servidor y sirviéndolo mediante un servidor web.
Las siguientes instrucciones utilizan [Nginx](https://nginx.org/) como servidor web y [PM2](https://pm2.keymetrics.io/) para mantener en ejecución el servidor de Node.js de un sitio con renderizado bajo demanda.
### Configurar tu VPS <a id="configurar-tu-vps"></a>
[Sección titulada «Configurar tu VPS»](#configurar-tu-vps)

1. Conéctate a tu VPS mediante SSH e instala tanto el servidor web como Git:

Los comandos del servidor de esta guía suponen que has iniciado sesión como `root`. Si utilizas otra cuenta, ejecuta los comandos administrativos con `sudo`.

*Ventana de terminal*

```shell
apt updateapt install nginx git
```
2. Clona tu proyecto de Astro en tu VPS, instala sus dependencias y compila tu sitio:

*Ventana de terminal*

```shell
cd /var/wwwgit clone YOUR_REPOSITORY_URL astrocd astronpm installnpm run build
```

### Desplegar un sitio estático <a id="desplegar-un-sitio-estático"></a>
[Sección titulada «Desplegar un sitio estático»](#desplegar-un-sitio-estático)

1. Crea un archivo de configuración de Nginx en `/etc/nginx/sites-available/astro` para servir la carpeta `dist/` generada:

*/etc/nginx/sites-available/astro*

```text
server {    listen 80;    server_name your.domain.com;
    root /var/www/astro/dist;    index index.html;    error_page 404 /404.html;
    location / {        try_files $uri $uri/ $uri.html =404;    }}
```
2. Habilita la configuración de Nginx y recarga Nginx:

*Ventana de terminal*

```shell
ln -s /etc/nginx/sites-available/astro /etc/nginx/sites-enabled/nginx -tsystemctl reload nginx
```

### Desplegar un sitio con renderizado bajo demanda <a id="desplegar-un-sitio-con-renderizado-bajo-demanda"></a>
[Sección titulada «Desplegar un sitio con renderizado bajo demanda»](#desplegar-un-sitio-con-renderizado-bajo-demanda)

1. Instala PM2 y utilízalo para iniciar el servidor de Node.js:

*Ventana de terminal*

```shell
npm install -g pm2HOST=127.0.0.1 PORT=4321 pm2 start dist/server/entry.mjs --name astro-app
```
2. Configura PM2 para reiniciar el servidor de Node.js después de un reinicio:

*Ventana de terminal*

```shell
pm2 startup && pm2 save
```
3. Crea un archivo de configuración de Nginx en `/etc/nginx/sites-available/astro` para reenviar las solicitudes al servidor de Node.js:

*/etc/nginx/sites-available/astro*

```text
server {    listen 80;    server_name your.domain.com;
    location / {        proxy_pass http://127.0.0.1:4321;        proxy_http_version 1.1;        proxy_set_header Host $host;        proxy_set_header X-Real-IP $remote_addr;        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;        proxy_set_header X-Forwarded-Proto $scheme;    }}
```
4. Habilita la configuración de Nginx y recarga Nginx:

*Ventana de terminal*

```shell
ln -s /etc/nginx/sites-available/astro /etc/nginx/sites-enabled/nginx -tsystemctl reload nginx
```

### Agregar HTTPS <a id="agregar-https"></a>
[Sección titulada «Agregar HTTPS»](#agregar-https)

Una vez que tu dominio apunte al VPS, puedes utilizar Certbot para configurar HTTPS, tanto para un despliegue estático como para uno con SSR. Asegúrate de que los puertos 80 y 443 sean accesibles.
1. Instala Certbot y su complemento para Nginx:

*Ventana de terminal*

```shell
apt install -y certbot python3-certbot-nginx
```
2. Solicita un certificado para tu dominio:

Reemplaza `your.domain.com` con tu dominio y sigue las instrucciones.

*Ventana de terminal*

```shell
certbot --nginx -d your.domain.com
```
3. Prueba la renovación automática del certificado:

*Ventana de terminal*

```shell
certbot renew --dry-run
```

### Actualizar tu sitio <a id="actualizar-tu-sitio"></a>
[Sección titulada «Actualizar tu sitio»](#actualizar-tu-sitio)

Para desplegar los cambios en tu sitio, descarga los últimos cambios del repositorio, instala las dependencias y vuelve a compilar el sitio:
*Ventana de terminal*

```shell
cd /var/www/astrogit pullnpm installnpm run build
```

Si tu sitio utiliza renderizado bajo demanda, reinicia el proceso de PM2 para que los cambios surtan efecto:
*Ventana de terminal*

```shell
pm2 restart astro-app
```

## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- [Guía de is\*hosting: despliega Astro en un VPS (estático y SSR)](https://blog.ishosting.com/en/astro-on-vps)
- [Centro de ayuda de is\*hosting para VPS](https://help.ishosting.com/en/virtual-private-servers)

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