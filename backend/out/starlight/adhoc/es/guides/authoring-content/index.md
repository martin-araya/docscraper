---
title: Creación de contenido en Markdown | Starlight
source_url: https://starlight.astro.build/es/guides/authoring-content
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:45.074038Z'
content_hash: 48b1aa28a9b34ee64ddf7a2002122bf619ad77d79d0d7285d586d734f7e52c8e
breadcrumbs: []
parent: null
order: 101
license: null
---

# Creación de contenido en Markdown <a id="_top"></a>

Starlight admite la gama completa de la sintaxis [Markdown](https://daringfireball.net/projects/markdown/) en archivos `.md`, así como el frontmatter en [YAML](https://dev.to/paulasantamaria/introduction-to-yaml-125f) para definir metadatos como el título y la descripción.
Por favor, asegúrate de consultar la documentación de [MDX](https://mdxjs.com/docs/what-is-mdx/#markdown) o [Markdoc](https://markdoc.dev/docs/syntax) si estás utilizando esos formatos de archivo, ya que el soporte y el uso de Markdown pueden variar.
## Frontmatter <a id="frontmatter"></a>

Puedes personalizar individualmente las páginas en Starlight estableciendo valores en el frontmatter.
El frontmatter se establece en la parte superior de tus archivos entre separadores `---`:
*src/content/docs/example.md*

```md
---title: Mi título de página---
El contenido de la página sigue luego de los `---`.
```

Cada página debe incluir al menos un `title`.
Consulta la [referencia de frontmatter](/es/reference/frontmatter/) para ver todos los campos disponibles y cómo añadir campos personalizados.
## Estilos en línea <a id="estilos-en-línea"></a>

El texto puede estar **en negrita**, *en cursiva*, o ~~tachado~~.
```md
El texto puede estar **en negrita**, _en cursiva_, o ~~tachado~~.
```

Puedes [enlazar a otra página](/es/getting-started/).
```md
Puedes [enlazar a otra página](/es/getting-started/).
```

Puedes resaltar `código en línea` con comillas invertidas.
```md
Puedes resaltar `código en línea` con comillas invertidas.
```

## Imágenes <a id="imágenes"></a>

Las imágenes en Starlight utilizan el [soporte de assets optimizados incorporado en Astro](https://docs.astro.build/es/guides/images/).
Markdown y MDX admiten la sintaxis Markdown para mostrar imágenes, que incluye alt-text para lectores de pantalla y tecnología de asistencia.
![Una ilustración de planetas y estrellas con la palabra “astro”](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```md
![Una ilustración de planetas y estrellas con la palabra “astro”](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```

También se admiten rutas de imágenes relativas para imágenes almacenadas localmente en tu proyecto.
*src/content/docs/page-1.md*

```md
![Una nave espacial en el espacio](../../assets/images/rocket.svg)
```

## Encabezados <a id="encabezados"></a>

Puedes estructurar el contenido utilizando encabezados. Los encabezados en Markdown se indican con uno o más `#` al comienzo de la línea.
### Cómo estructurar el contenido de la página en Starlight <a id="cómo-estructurar-el-contenido-de-la-página-en-starlight"></a>

Starlight está configurado para utilizar automáticamente el título de tu página como un encabezado de nivel superior y se incluirá un encabezado “Visión general” en la parte superior de la tabla de contenido de cada página. Recomendamos comenzar cada página con contenido de texto de párrafo regular y utilizar encabezados dentro de la página a partir de `<h2>` en adelante:
```md
---title: Guía de Markdowndescription: Cómo utilizar Markdown en Starlight---
Esta página describe cómo utilizar Markdown en Starlight.
## Estilos en línea
## Encabezados
```

### Enlaces de anclaje automáticos para encabezados. <a id="enlaces-de-anclaje-automáticos-para-encabezados"></a>

Al utilizar encabezados en Markdown, se generan automáticamente enlaces de anclaje para que puedas vincular directamente a ciertas secciones de tu página:
```md
---title: Mi página de contenidodescription: Cómo utilizar los enlaces de anclaje integrados de Starlight.---
## Introducción
Puedo enlazar a [mi conclusión](#conclusión) más abajo en la misma página.
## Conclusión
`https://mi-sitio.com/page1/#introduction` navega directamente a mi Introducción.
```

Los encabezados de nivel 2 (`<h2>`) y nivel 3 (`<h3>`) aparecerán automáticamente en la tabla de contenido de la página.
Aprende más sobre cómo Astro procesa los `id`s de los encabezados en [la documentación de Astro](https://docs.astro.build/es/guides/markdown-content/#ids-de-encabezado)
## Apartados <a id="apartados"></a>

Los apartados (también conocidos como “apartados” o ”contenido destacado”) son útiles para mostrar información secundaria junto al contenido principal de una página.
Starlight proporciona una sintaxis personalizada de Markdown para renderizar apartados. Los bloques de apartados se indican utilizando un par de triples dos puntos `:::` para envolver tu contenido, y pueden ser de tipo `note`, `tip`, `caution` o `danger`.
Puedes anidar cualquier otro tipo de contenido Markdown dentro de un apartado, pero los apartados son más adecuados para fragmentos de contenido cortos y concisos.
### Nota de apartados <a id="nota-de-apartados"></a>

```md
:::noteStarlight es un conjunto de herramientas para sitios de documentación construido con [Astro](https://astro.build/). Puedes comenzar con este comando:
``` shnpm run create astro@latest --template starlight```
:::
```

### Títulos personalizados para los apartados <a id="títulos-personalizados-para-los-apartados"></a>

Puedes especificar un título personalizado para el apartado utilizando corchetes cuadrados después del tipo del apartado, por ejemplo, `:::tip[¿Sabías esto?]`.
```md
:::tip[¿Sabías esto?]Astro te ayuda a construir sitios web más rápidos con la [“Arquitectura de Islas”](https://docs.astro.build/es/concepts/islands/).:::
```

### Iconos personalizados para los apartados <a id="iconos-personalizados-para-los-apartados"></a>

Puedes especificar un icono personalizado para el apartado entre llaves, después del tipo de apartado o de [título personalizado](#t%C3%ADtulos-personalizados-para-los-apartados), p. ej., `:::tip{icon="heart"}` o `:::tip[¿Sabías esto?]{icon="heart"}`, respectivamente.
El nombre del icono debe ser el de [uno de los iconos integrados de Starlight](/es/reference/icons/#todos-los-iconos).
```md
:::tip{icon="heart"}Astro te ayuda a construir sitios web más rápidos con la [“Arquitectura de Islas”](https://docs.astro.build/es/concepts/islands/).:::
```

### Más tipos de apartados <a id="más-tipos-de-apartados"></a>

Los apartados de caution y danger son útiles para llamar la atención del usuario sobre detalles que podrían generar problemas. Si te encuentras utilizando estos tipos de apartados con frecuencia, también puede ser una señal de que lo que estás documentando podría beneficiarse de una reestructuración o rediseño.
```md
:::cautionSi no estás seguro de si deseas un sitio de documentación increíble, piénsalo dos veces antes de usar [Starlight](/es/).:::
:::dangerTus usuarios pueden ser más productivos y encontrar más fácil de usar tu producto gracias a las útiles características de Starlight.
- Navegación clara- Tema de color configurable por el usuario- [Soporte de i18n](/es/guides/i18n/)
:::
```

## Citas en bloque <a id="citas-en-bloque"></a>

>
> Esto es una cita en bloque, que se utiliza comúnmente para citar a otra persona o documento.
> Las citas en bloque se indican con un `>` al inicio de cada línea.

```md
> Esto es una cita en bloque, que se utiliza comúnmente para citar a otra persona o documento.>> Las citas en bloque se indican con un `>` al inicio de cada línea.
```

## Bloques de código <a id="bloques-de-código"></a>

Un bloque de código se indica con un bloque de tres comillas invertidas `` ``` `` al inicio y al final. Puedes indicar el lenguaje de programación que se está utilizando después de las comillas invertidas de apertura.
```js
// Código JavaScript con resaltado de sintaxis.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};
```

```md
``` js// Código JavaScript con resaltado de sintaxis.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};```
```

### Características de Expressive Code <a id="características-de-expressive-code"></a>

Starlight usa [Expressive Code](https://expressive-code.com/) para ampliar las posibilidades de formato de los bloques de código.
Los marcadores de texto de Expressive Code y los plugins de marcos de ventana están habilitados de forma predeterminada.
El renderizado de los bloques de código se puede configurar utilizando la opción de configuración [`expressiveCode`](/es/reference/configuration/#expressivecode) de Starlight.
#### Marcadores de texto <a id="marcadores-de-texto"></a>

Puedes resaltar líneas específicas o partes de tus bloques de código utilizando [los marcadores de texto de Expressive Code](https://expressive-code.com/key-features/text-markers/) en la línea de apertura de tu bloque de código.
Usa llaves (`{ }`) para resaltar líneas enteras, y comillas para resaltar cadenas de texto.
Hay tres estilos de resaltado: neutral para llamar la atención sobre el código, verde para indicar código insertado y rojo para indicar código eliminado.
Tanto el texto como las líneas enteras pueden marcarse con el marcador predeterminado, o en combinación con `ins=` y `del=` para producir el resaltado deseado.
Expressive Code proporciona varias opciones para personalizar la apariencia visual de tus ejemplos de código.
Muchas de estas opciones se pueden combinar, para obtener ejemplos de código altamente ilustrativos.
Por favor, explora la [documentación de Expressive Code](https://expressive-code.com/key-features/text-markers/#configuration) para ver las extensas opciones disponibles.
Algunos de los ejemplos más comunes se muestran a continuación:
- [Marca líneas enteras y rangos de líneas usando el marcador `{ }`](https://expressive-code.com/key-features/text-markers/#marking-full-lines--line-ranges):

[Markdown/MDX](#tab-panel-0-0)[Markdoc](#tab-panel-0-1)`` ```js {2-3}function demo() {  // Esta línea (#2) y la siguiente están resaltadas  return 'Esta es la línea #3 de este fragmento';}``` ```` ```js {% meta="{2-3}" %}function demo() {  // Esta línea (#2) y la siguiente están resaltadas  return 'Esta es la línea #3 de este fragmento';}``` ``

```js
function demo() {  // Esta línea (#2) y la siguiente están resaltadas  retrun 'Esta es la línea #3 de este fragmento'}
```
- [Marca selecciones de texto usando el marcador `" "` o expresiones regulares](https://expressive-code.com/key-features/text-markers/#marking-individual-text-inside-lines):

[Markdown/MDX](#tab-panel-1-0)[Markdoc](#tab-panel-1-1)`` ```js "Términos individuales" /También.*compatibles/// Términos individuales también pueden ser resaltadosfunction demo() {  return 'También las expresiones regulares son compatibles';}``` ```` ```js {% meta="'Términos individuales' /También.*compatibles/" %}// Términos individuales también pueden ser resaltadosfunction demo() {  return 'También las expresiones regulares son compatibles';}``` ``

```js
// Términos individuales también pueden ser resaltadosfunction demo() {  return 'También las expresiones regulares son compatibles';}
```
- [Marca texto o líneas como insertadas o eliminadas con `ins` o `del`](https://expressive-code.com/key-features/text-markers/#selecting-inline-marker-types-mark-ins-del):

[Markdown/MDX](#tab-panel-2-0)[Markdoc](#tab-panel-2-1)`` ```js "return true;" ins="insertados" del="eliminados"function demo() {  console.log('Estos son tipos de marcadores insertados y eliminados');  // La declaración de retorno utiliza el tipo de marcador predeterminado  return true;}``` ```` ```js {% meta="'return true;' ins='insertados' del='eliminados'" %}function demo() {  console.log('Estos son tipos de marcadores insertados y eliminados');  // La declaración de retorno utiliza el tipo de marcador predeterminado  return true;}``` ``

```js
function demo() {  console.log('Estos son tipos de marcadores insertados y eliminados');  // La declaración de retorno utiliza el tipo de marcador predeterminado  return true;}
```
- [Combina el resaltado de sintaxis con la sintaxis similar a `diff`](https://expressive-code.com/key-features/text-markers/#combining-syntax-highlighting-with-diff-like-syntax):

[Markdown/MDX](#tab-panel-3-0)[Markdoc](#tab-panel-3-1)`` ```diff lang="js"  function thisIsJavaScript() {    // ¡El bloque completo se resalta como JavaScript,    // y aún podemos añadir marcadores de diferencias a él!-   console.log('Código antiguo a eliminar')+   console.log('¡Nuevo y brillante código!')  }``` ```` ```diff {% meta="lang='js'" %}  function thisIsJavaScript() {    // ¡El bloque completo se resalta como JavaScript,    // y aún podemos añadir marcadores de diferencias a él!-   console.log('Código antiguo a eliminar')+   console.log('¡Nuevo y brillante código!')  }``` ``

```js
function thisIsJavaScript() {  // ¡El bloque completo se resalta como JavaScript,  // y aún podemos añadir marcadores de diferencias a él!  console.log('Código antiguo a eliminar')  console.log('¡Nuevo y brillante código!')}
```

#### Marcos y títulos <a id="marcos-y-títulos"></a>

Los bloques de código se pueden representar dentro de un marco similar a una ventana.
Un marco que se parece a una ventana de código se utilizará para todos los demás lenguajes de programación (por ejemplo, `bash`o `sh`).
Otros lenguajes se muestran dentro de un marco de estilo de editor de código si incluyen un título.
Un título opcional del bloque de código se puede establecer con un atributo `title="..."` después de las comillas invertidas de apertura del bloque de código y el identificador del lenguaje, o con un comentario del nombre del archivo en las primeras líneas del código.
- [Markdown/MDX](#tab-panel-4-0)[Markdoc](#tab-panel-4-1)`` ```js// mi-archivo-de-prueba.jsconsole.log('¡Hola mundo!');``` ```` ```js// mi-archivo-de-prueba.jsconsole.log('¡Hola mundo!');``` ``

*mi-archivo-de-prueba.js*

```js
console.log('¡Hola mundo!');
```
- [Agrega un título a la ventana Terminal](https://expressive-code.com/key-features/frames/#terminal-frames)

[Markdown/MDX](#tab-panel-5-0)[Markdoc](#tab-panel-5-1)`` ```bash title="Instalando dependencias…"npm install``` ```` ```bash {% title="Instalando dependencias…" %}npm install``` ``

*Instalando dependencias…*

```bash
npm install
```
- [Desactiva los marcos de ventana con `frame="none"`](https://expressive-code.com/key-features/frames/#overriding-frame-types)

[Markdown/MDX](#tab-panel-6-0)[Markdoc](#tab-panel-6-1)`` ```bash frame="none"echo "Esto no se renderiza como una terminal a pesar de usar el lenguaje bash"``` ```` ```bash {% frame="none" %}echo "Esto no se renderiza como una terminal a pesar de usar el lenguaje bash"``` ``

```bash
echo "Esto no se renderiza como una terminal a pesar de usar el lenguaje bash"
```

## Details <a id="details"></a>

Los details (también conocidos como “revelaciones” o “acordeones”) son útiles para ocultar contenido que no es inmediatamente relevante.
Los usuarios pueden hacer clic en un breve resumen para expandir y ver el contenido completo.
Usa el elemento HTML estándar [`<details>`](https://developer.mozilla.org/es/docs/Web/HTML/Element/details) y [`<summary>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/summary) en tu contenido Markdown para crear un widget de revelación.
Puedes anidar cualquier otra sintaxis de Markdown dentro de un elemento `<details>`.
> **¿Dónde y cuándo es más visible la constelación de Andrómeda?**

La [constelación de Andrómeda](https://es.wikipedia.org/wiki/Andr%C3%B3meda_(constelaci%C3%B3n)) es más visible en el cielo nocturno durante el mes de noviembre en latitudes entre `+90°` y `−40°`.
```md
<details><summary>¿Dónde y cuándo es más visible la constelación de Andrómeda?</summary>
La [constelación de Andrómeda](<https://es.wikipedia.org/wiki/Andr%C3%B3meda_(constelaci%C3%B3n)>) es más visible en el cielo nocturno durante el mes de noviembre en latitudes entre `+90°` y `−40°`.
</details>
```

## Notas a pie de página <a id="notas-a-pie-de-página"></a>

Las [notas a pie de página](https://www.markdownguide.org/extended-syntax/#footnotes) resultan útiles para añadir referencias breves o aclaraciones sin interrumpir la fluidez del contenido. Aparecen como enlaces numerados en superíndice que remiten al texto al que se hace referencia, que se recoge al final de la página.
Define una nota a pie de página usando corchetes con un símbolo de intercalación y una referencia numerada:
```md
Aquí hay una nota al pie de página[^1] seguida de un texto adicional.
[^1]: Mi referencia.
```

## Otras características comunes de Markdown <a id="otras-características-comunes-de-markdown"></a>

Starlight admite todas las demás sintaxis de autoría de Markdown, como listas y tablas. Puedes consultar la [Guía de referencia de Markdown](https://www.markdownguide.org/cheat-sheet/) para obtener una descripción general rápida de todos los elementos de sintaxis de Markdown.
## Configuración avanzada de Markdown y MDX <a id="configuración-avanzada-de-markdown-y-mdx"></a>

Starlight renderiza Markdown y MDX usando el [`markdown.processor`](https://docs.astro.build/es/reference/configuration-reference/#markdownprocessor) configurable de Astro. Puedes añadir compatibilidad con sintaxis y comportamientos personalizados pasando plugins y opciones a tu procesador configurado. Consulta [“Plugins del procesador de Markdown”](https://docs.astro.build/es/guides/markdown-content/#markdown-processor-plugins) en la documentación de Astro para obtener más información.
## Markdoc <a id="markdoc"></a>

Starlight admite la creación de contenido en Markdoc utilizando la integración experimental de [Astro Markdoc](https://docs.astro.build/es/guides/integrations-guide/markdoc/) y el preset de Starlight Markdoc.
### Crea un nuevo proyecto con Markdoc <a id="crea-un-nuevo-proyecto-con-markdoc"></a>

Empieza un nuevo proyecto en Starlight con Markdoc preconfigurado usando `create astro`:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/markdoc
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/markdoc
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/markdoc
```

### Agrega Markdoc a un proyecto existente <a id="agrega-markdoc-a-un-proyecto-existente"></a>

Si ya tienes un sitio Starlight y quieres agregar Markdoc, sigue estos pasos.
1. Agrega la integración de Markdoc de Astro:
[npm](#tab-panel-8-0)[pnpm](#tab-panel-8-1)[Yarn](#tab-panel-8-2)`npx astro add markdoc``pnpm astro add markdoc``yarn astro add markdoc`
2. Instala el preajuste de Starlight Markdoc:
[npm](#tab-panel-9-0)[pnpm](#tab-panel-9-1)[Yarn](#tab-panel-9-2)`npm install @astrojs/starlight-markdoc``pnpm add @astrojs/starlight-markdoc``yarn add @astrojs/starlight-markdoc`
3. Crea un archivo de configuración de Markdoc en `markdoc.config.mjs` y utiliza el preset de Starlight Markdoc:

```js
import { defineMarkdocConfig } from '@astrojs/markdoc/config';import starlightMarkdoc from '@astrojs/starlight-markdoc';
export default defineMarkdocConfig({  extends: [starlightMarkdoc()],});
```

Para obtener más información sobre la sintaxis y las características de Markdoc, consulta la [documentación de Markdoc](https://markdoc.dev/docs/syntax) o la [guía de integración de Astro Markdoc](https://docs.astro.build/es/guides/integrations-guide/markdoc/).
### Configuración del ajuste preestablecido Markdoc <a id="configuración-del-ajuste-preestablecido-markdoc"></a>

El preajuste `starlightMarkdoc()` admite las siguientes opciones de configuración:
#### `headingLinks` <a id="headinglinks"></a>

**tipo:** `boolean`  

**por defecto:** `true`
Determina si los encabezados se renderizan con un enlace en el que se puede hacer clic.
Equivalente a la opción [`markdown.headingLinks`](/es/reference/configuration/#markdown), que se aplica a los archivos Markdown y MDX.
```js
export default defineMarkdocConfig({  // Deshabilita el soporte por defecto para los enlaces de los encabezados  extends: [starlightMarkdoc({ headingLinks: false })],});
```