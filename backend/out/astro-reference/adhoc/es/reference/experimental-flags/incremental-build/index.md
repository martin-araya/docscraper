---
title: Compilaciones estáticas incrementales experimentales | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/incremental-build
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:07.420542Z'
content_hash: 03e8f0ab887057a017b414f179c7e43dbc7f1f4de77b53eef4cb925b40002ae2
breadcrumbs: []
parent: null
order: 165
license: null
source_type: file
extracted_at: '2026-11-30T21:40:07.420542+00:00'
---

# Compilaciones estáticas incrementales experimentales <a id="_top"></a>

**Tipo:** `boolean`  

**Por defecto:** `false`

	**Agregado en:**
	`astro@7.2.0`
	
	

Esta funcionalidad experimental reutiliza la salida de una compilación anterior para que las páginas sin cambios no se vuelvan a renderizar.
Cuando está habilitada, Astro puede omitir una página estática generada por [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths) si tanto sus datos como el código del que depende no han cambiado desde la última compilación. Puedes marcar los datos de una página devolviendo una `cacheKey` para ella, y Astro rastrea el código aplicando un hash al grafo de dependencias de módulos de la página. Cuando ambos coinciden con la compilación anterior, Astro copia la salida previa en lugar de renderizar la página nuevamente.
En sitios grandes donde la mayoría de las páginas cambian con poca frecuencia, esto puede reducir significativamente los tiempos de compilación porque se omite el renderizado de páginas que producirían una salida idéntica.
Para habilitar las compilaciones incrementales, añade la opción a tu configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  experimental: {    incrementalBuild: true,  },});
```

## Proporcionar una clave de caché <a id="proporcionar-una-clave-de-caché"></a>
[Sección titulada «Proporcionar una clave de caché»](#proporcionar-una-clave-de-caché)

Solo las páginas devueltas por `getStaticPaths()` que incluyan una `cacheKey` pueden omitirse. Todas las demás páginas, incluidas las páginas estáticas que no utilizan `getStaticPaths()`, se renderizan en cada compilación.
Una `cacheKey` es una cadena que identifica los datos utilizados para renderizar una página. Elige un valor que cambie cada vez que cambie el contenido de la página, como un hash de contenido, un número de versión o una marca de tiempo actualizada desde tu fuente de datos. Astro vuelve a renderizar la página cuando su `cacheKey` difiere de la compilación anterior, y reutiliza la salida previa cuando es la misma.
*src/pages/blog/\[slug\].astro*

```text
---export async function getStaticPaths() {  const posts = await fetchPosts();
  return posts.map((post) => ({    params: { slug: post.slug },    props: { post },    cacheKey: post.updatedAt,  }));}---
```

Cuando generas páginas desde una [colección de contenido (EN)](/es/guides/content-collections/), un loader puede proporcionar un [`digest` (EN)](/es/reference/content-loader-reference/#dataentrydigest) para cada entrada. El loader es responsable de actualizar este valor cada vez que cambien los datos de la entrada. Esto lo convierte en una `cacheKey` conveniente:
*src/pages/docs/\[...slug\].astro*

```text
---import { getCollection, render } from "astro:content";
export async function getStaticPaths() {  const entries = await getCollection("docs");
  return entries.map((entry) => ({    params: { slug: entry.id },    props: { entry },    cacheKey: String(entry.digest),  }));}
const { entry } = Astro.props;const { Content } = await render(entry);---
```

## Cómo se invalidan las páginas <a id="cómo-se-invalidan-las-páginas"></a>
[Sección titulada «Cómo se invalidan las páginas»](#cómo-se-invalidan-las-páginas)

Una página con una `cacheKey` coincidente aún se vuelve a renderizar cuando cambia el código del que depende. Astro aplica un hash al grafo de dependencias de módulos de la página, incluido el contenido de sus layouts, componentes y archivos importados, por lo que editar cualquiera de ellos invalida las páginas que los utilizan. Cambiar tu configuración de Astro o las dependencias de tu proyecto invalida toda la caché, ya que pueden afectar la salida de cada página.
Las páginas que se eliminan de `getStaticPaths()` entre compilaciones tienen su salida previa limpiada automáticamente.
## Preservar la caché entre compilaciones <a id="preservar-la-caché-entre-compilaciones"></a>
[Sección titulada «Preservar la caché entre compilaciones»](#preservar-la-caché-entre-compilaciones)

Astro almacena la caché incremental en el [`cacheDir` (EN)](/es/reference/configuration-reference/#cachedir) de tu proyecto, que es `node_modules/.astro/` por defecto. Esto contiene tanto el manifiesto de compilación como la salida reutilizable de las páginas renderizadas previamente. El directorio de salida se vacía al inicio de cada compilación, y las páginas omitidas se restauran desde `cacheDir`.
Para que las páginas puedan omitirse en un entorno de integración continua, `cacheDir` debe restaurarse antes de ejecutar `` astro build ``. Guarda en caché y restaura este único directorio entre compilaciones; nada más necesita persistir. Si falta, Astro vuelve a renderizar cada página.
Para ignorar la caché y volver a renderizar cada página, ejecuta `` astro build --force ``. Astro seguirá escribiendo una caché nueva para la siguiente compilación.
## Limitaciones <a id="limitaciones"></a>
[Sección titulada «Limitaciones»](#limitaciones)

Esta funcionalidad experimental actualmente tiene las siguientes limitaciones:
- **`build.concurrency`**: La caché incremental se desactiva cuando [`build.concurrency` (EN)](/es/reference/configuration-reference/#buildconcurrency) es mayor que `1`. Astro registra una advertencia y vuelve a renderizar cada página.
- **Islas del servidor**: Las páginas que renderizan [islas del servidor (EN)](/es/guides/server-islands/) incrustan props con una clave que se [regenera en cada compilación por defecto (EN)](/es/guides/server-islands/#reusing-the-encryption-key). Se vuelven a renderizar cada vez. Para almacenar en caché estas páginas y reutilizarlas entre compilaciones, establece una `ASTRO_KEY` estable. Cambiar la clave las invalida, asegurando que su contenido incrustado siga siendo descifrable.
- **Middleware**: Los cambios en tu [middleware (EN)](/es/guides/middleware/) no invalidan las páginas en caché. Si tu middleware cambia el HTML de las páginas prerenderizadas, ejecuta `` astro build --force `` después de editarlo.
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