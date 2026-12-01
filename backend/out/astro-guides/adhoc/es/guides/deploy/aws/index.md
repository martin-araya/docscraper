---
title: Despliega tu sitio de Astro en AWS | Docs
source_url: https://docs.astro.build/es/guides/deploy/aws
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.774914Z'
content_hash: 47dd4e71f419c08989b32a41d9672daa1005e9b14bdba1e046ca0058136d8214
breadcrumbs: []
parent: null
order: 68
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.774914+00:00'
---

# Despliega tu sitio de Astro en AWS <a id="_top"></a>

[AWS](https://aws.amazon.com/) es una plataforma integral de alojamiento de aplicaciones web que puede utilizarse para desplegar un sitio de Astro.
Desplegar tu proyecto en AWS requiere usar la [consola de AWS](https://aws.amazon.com/console/). (La mayoría de estas acciones también se pueden realizar mediante la [CLI de AWS](https://aws.amazon.com/cli/)). Esta guía te guiará paso a paso para desplegar tu sitio en AWS utilizando [AWS Amplify](https://aws.amazon.com/amplify/), [alojamiento de sitios web estáticos en S3](https://aws.amazon.com/s3/) y [CloudFront](https://aws.amazon.com/cloudfront/).
## AWS Amplify <a id="aws-amplify"></a>
[Sección titulada «AWS Amplify»](#aws-amplify)

AWS Amplify es un conjunto de herramientas y funciones diseñadas específicamente para permitir a los desarrolladores web frontend y móviles construir aplicaciones full-stack en AWS de forma rápida y sencilla. Puedes desplegar tu proyecto de Astro como un sitio estático o como un sitio renderizado en el servidor.
### Sitio estático <a id="sitio-estático"></a>
[Sección titulada «Sitio estático»](#sitio-estático)

Tu proyecto de Astro es un sitio estático por defecto.
1. Crea un nuevo proyecto en Amplify Hosting.
2. Conecta tu repositorio a Amplify.
3. Modifica tu configuración de compilación para que coincida con el proceso de compilación de tu proyecto.




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - npm ci    build:      commands:        - npm run build  artifacts:    baseDirectory: /dist    files:      - '**/*'  cache:    paths:      - node_modules/**/* ``
	

	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - npm i -g pnpm        - pnpm config set store-dir .pnpm-store        - pnpm i    build:      commands:        - pnpm run build  artifacts:    baseDirectory: /dist    files:      - '**/*'  cache:    paths:      - .pnpm-store/**/* ``
	

	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - yarn install    build:      commands:        - yarn build  artifacts:    baseDirectory: /dist    files:      - '**/*'  cache:    paths:      - node_modules/**/* ``

Amplify desplegará automáticamente tu sitio web y lo actualizará cada vez que envíes un commit a tu repositorio.
### Adaptador para renderizado bajo demanda <a id="adaptador-para-renderizado-bajo-demanda"></a>
[Sección titulada «Adaptador para renderizado bajo demanda»](#adaptador-para-renderizado-bajo-demanda)

Para desplegar tu proyecto como un sitio renderizado en el servidor, necesitarás usar el [adaptador de AWS Amplify mantenido por la comunidad](https://github.com/alexnguyennz/astro-aws-amplify) y realizar algunos cambios en tu configuración.
Primero, instala el adaptador de Amplify.
- 
							[
								
								npm
							](#tab-panel-1-0)
						
- 
							[
								
								pnpm
							](#tab-panel-1-1)
						
- 
							[
								
								Yarn
							](#tab-panel-1-2)
						

*Ventana de terminal*

```shell
npm install astro-aws-amplify
```

*Ventana de terminal*

```shell
pnpm add astro-aws-amplify
```

*Ventana de terminal*

```shell
yarn add astro-aws-amplify
```

Luego, en tu archivo `astro.config.*`, añade el adaptador y establece el output en `server`.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import awsAmplify from 'astro-aws-amplify';
export default defineConfig({  // ...  output: "server",  adapter: awsAmplify(),});
```

Una vez instalado el adaptador, puedes configurar tu proyecto de Amplify.
1. Crea un nuevo proyecto en Amplify Hosting.
2. Conecta tu repositorio a Amplify.
3. Modifica tu configuración de compilación para adaptarla al proceso de compilación del adaptador, ya sea editando los ajustes de compilación en la consola de AWS o añadiendo un archivo `amplify.yaml` en la raíz de tu proyecto.




	
				
					
							[
								
								npm
							](#tab-panel-2-0)
						
							[
								
								pnpm
							](#tab-panel-2-1)
						
							[
								
								Yarn
							](#tab-panel-2-2)
						
				
			
	
	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - npm ci --cache .npm --prefer-offline    build:      commands:        - npm run build        - mv node_modules ./.amplify-hosting/compute/default  artifacts:    baseDirectory: .amplify-hosting    files:      - '**/*'  cache:    paths:      - .npm/**/* ``
	

	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - npm i -g pnpm        - pnpm config set store-dir .pnpm-store        - pnpm i    build:      commands:        - pnpm run build        - mv node_modules ./.amplify-hosting/compute/default  artifacts:    baseDirectory: .amplify-hosting    files:      - '**/*'  cache:    paths:      - .pnpm-store/**/* ``
	

	
	
		`` version: 1frontend:  phases:    preBuild:      commands:        - yarn install    build:      commands:        - yarn build        - mv node_modules ./.amplify-hosting/compute/default  artifacts:    baseDirectory: .amplify-hosting    files:      - '**/*'  cache:    paths:      - node_modules/**/* ``

Amplify desplegará automáticamente tu sitio web y lo actualizará cada vez que envíes un commit a tu repositorio.
Consulta la [guía de despliegue de Astro de AWS](https://docs.aws.amazon.com/amplify/latest/userguide/get-started-astro.html) para obtener más información.
## Alojamiento de sitios web estáticos en S3 <a id="alojamiento-de-sitios-web-estáticos-en-s3"></a>
[Sección titulada «Alojamiento de sitios web estáticos en S3»](#alojamiento-de-sitios-web-estáticos-en-s3)

S3 es el punto de partida de cualquier aplicación. Es donde se almacenan los archivos de tu proyecto y otros recursos. S3 cobra por el almacenamiento de archivos y por la cantidad de solicitudes. Puedes encontrar más información sobre S3 en la [documentación de AWS](https://aws.amazon.com/s3/).
1. Crea un bucket de S3 con el nombre de tu proyecto.
2. Desactiva **“Bloquear todo el acceso público”**. Por defecto, AWS configura todos los buckets para que sean privados. Para hacerlo público, debes desmarcar la casilla “Bloquear acceso público” en las propiedades del bucket.
3. Sube tus archivos compilados ubicados en `dist` a S3. Puedes hacerlo manualmente en la consola o usar la CLI de AWS. Si usas la CLI de AWS, utiliza el siguiente comando después de [autenticarte con tus credenciales de AWS](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html):

```plaintext
aws s3 cp dist/ s3://<BUCKET_NAME>/ --recursive
```
4. Actualiza la política de tu bucket para permitir el acceso público. Puedes encontrar esta configuración en **Permisos \> Política de bucket** dentro de las propiedades del bucket.

```json
{  "Version": "2012-10-17",  "Statement": [    {      "Sid": "PublicReadGetObject",      "Effect": "Allow",      "Principal": "*",      "Action": "s3:GetObject",      "Resource": "arn:aws:s3:::<BUCKET_NAME>/*"    }  ]}
```
5. Habilita el alojamiento de sitios web para tu bucket. Puedes encontrar esta configuración en **Propiedades \> Alojamiento de sitios web estáticos** dentro de tu bucket. Configura tu documento de índice como `index.html` y tu documento de error como `404.html`. Finalmente, puedes encontrar la nueva URL de tu sitio web en  **Propiedades \> Alojamiento de sitios web estáticos**.

## S3 con CloudFront <a id="s3-con-cloudfront"></a>
[Sección titulada «S3 con CloudFront»](#s3-con-cloudfront)

CloudFront es un servicio web que proporciona capacidades de red de distribución de contenido (CDN). Se utiliza para almacenar en caché el contenido de un servidor web y distribuirlo a los usuarios finales. CloudFront cobra por la cantidad de datos transferidos. Añadir CloudFront a tu bucket de S3 es más rentable y ofrece una entrega más rápida.
Para conectar S3 con CloudFront, crea una distribución de CloudFront con los siguientes valores:
- **Dominio de origen:** El endpoint del sitio web estático de tu bucket de S3. Puedes encontrar tu endpoint en **Propiedades \> Alojamiento de sitios web estáticos** dentro de tu bucket de S3. Alternativamente, puedes seleccionar tu bucket de S3 y hacer clic en el aviso para reemplazar la dirección de tu bucket con el endpoint estático de tu bucket.
- **Política de protocolo de visor:** “Redirect to HTTPS”

Esta configuración servirá tu sitio utilizando la red CDN de CloudFront. Puedes encontrar la URL de tu distribución de CloudFront en **Distributions \> Domain name**.
## Despliegue continuo con GitHub Actions <a id="despliegue-continuo-con-github-actions"></a>
[Sección titulada «Despliegue continuo con GitHub Actions»](#despliegue-continuo-con-github-actions)

Existen muchas formas de configurar el despliegue continuo para AWS. Una opción para el código alojado en GitHub es utilizar [GitHub Actions](https://github.com/features/actions) para desplegar tu sitio web cada vez que envíes un commit.
1. Crea una nueva política en tu cuenta de AWS usando [IAM](https://aws.amazon.com/iam/) con los siguientes permisos. Esta política te permitirá subir los archivos compilados a tu bucket de S3 e invalidar los archivos de la distribución de CloudFront cada vez que envíes un commit.

```json
{  "Version": "2012-10-17",  "Statement": [      {          "Sid": "VisualEditor0",          "Effect": "Allow",          "Action": [              "s3:PutObject",              "s3:ListBucket",              "s3:DeleteObject",              "cloudfront:CreateInvalidation"          ],          "Resource": [              "<DISTRIBUTION_ARN>",              "arn:aws:s3:::<BUCKET_NAME>/*",              "arn:aws:s3:::<BUCKET_NAME>"          ]      }  ]}
```
2. Crea un nuevo usuario de IAM y adjúntale la política. Esto te proporcionará tu `AWS_SECRET_ACCESS_KEY` y `AWS_ACCESS_KEY_ID`.
3. Añade este flujo de trabajo de ejemplo a tu repositorio en `.github/workflows/deploy.yml` y envíalo a GitHub. Necesitarás añadir `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `BUCKET_ID`, y `DISTRIBUTION_ID` como “secretos” en tu repositorio de GitHub dentro de **Settings** \> **Secrets** \> **Actions**. Haz clic en `New repository secret` para añadir cada uno.

```yaml
name: Deploy Website
on:  push:    branches:      - main
jobs:  deploy:    runs-on: ubuntu-latest    steps:      - name: Checkout        uses: actions/checkout@v7      - name: Configure AWS Credentials        uses: aws-actions/configure-aws-credentials@v6        with:          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}          aws-region: us-east-1      - name: Install modules        run: npm ci      - name: Build application        run: npm run build      - name: Deploy to S3        run: aws s3 sync --delete ./dist/ s3://${{ secrets.BUCKET_ID }}      - name: Create CloudFront invalidation        run: aws cloudfront create-invalidation --distribution-id ${{ secrets.DISTRIBUTION_ID }} --paths "/*"
```

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Desplegar Astro en AWS Amplify](https://www.launchfa.st/blog/deploy-astro-aws-amplify)
- [Desplegar Astro en AWS Elastic Beanstalk](https://www.launchfa.st/blog/deploy-astro-aws-elastic-beanstalk)
- [Desplegar Astro en Amazon ECS en AWS Fargate](https://www.launchfa.st/blog/deploy-astro-aws-fargate)
- [Solución de problemas en despliegues SSR en Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/troubleshooting-ssr-deployment.html)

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