---
title: Referencia de directivas de maquetado | Docs
source_url: https://docs.astro.build/es/reference/directives-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:59.456609Z'
content_hash: 8170276e5e558c47a3409a5863a793a9d26bb7ce55aa7d21f4b09386b82c0749
breadcrumbs: []
parent: null
order: 9
license: null
source_type: file
extracted_at: '2026-11-30T21:39:59.456609+00:00'
---

# Referencia de directivas de maquetado <a id="_top"></a>

**Las directivas de maquetado** son atributos especiales de HTML disponibles dentro del maquetado de los componentes de Astro (archivos `.astro`), algunas de ellas también pueden usarse en archivos `.mdx`.
Las directivas de maquetado se utilizan para controlar el comportamiento de un elemento o componente de cierta forma. Una directiva de maquetado puede habilitar alguna característica del compilador que te haga la vida más fácil (como usar `class:list` en lugar de `class`). O bien, una directiva puede decirle al compilador de Astro que haga algo especial con ese componente (como hidratar con `client:load`).
Esta página describe todas las directivas de maquetado disponibles en Astro y cómo funcionan.
## Reglas <a id="reglas"></a>
[Sección titulada «Reglas»](#reglas)

Para que una directiva de maquetado sea válida, debes:
- Incluir dos puntos `:` en su nombre, usando la forma `X:Y` (ej.: `client:load`).
- Ser visible para el compilador (ej.: `` <X {...attr}> `` no funcionaría si `attr` contuviera una directiva).

Algunas directivas de plantilla, no todas, pueden tomar un valor personalizado:
- `` <X client:load /> `` (no toma valor)
- `` <X class:list={['some-css-class']} /> `` (toma una matriz)

Una directiva de maquetado nunca se incluye directamente en el HTML del compilado final de un componente.
## Directivas comunes <a id="directivas-comunes"></a>
[Sección titulada «Directivas comunes»](#directivas-comunes)

### `class:list` <a id="classlist"></a>
[Sección titulada «class:list»](#classlist)

`class:list={...}` toma un array de clases y los convierte en un string. Esto está impulsado por la popular biblioteca auxiliar de [@lukeed](https://github.com/lukeed/clsx) llamada [clsx](https://github.com/lukeed/clsx).
`class:list` toma un array de varios tipos de valores posibles diferentes:
- `string`: Agregado al elemento `class`
- `Object`: Todas las keys verdaderas se agregan al elemento `class`
- `Array`: aplanado
- `false`, `null`, o `undefined`: Omitido

```text
<!-- Esto --><span class:list={[ 'hello goodbye', { world: true }, [ 'friend' ] ]} /><!-- Se convierte en --><span class="hello goodbye world friend"></span>
```

### `set:html` <a id="sethtml"></a>
[Sección titulada «set:html»](#sethtml)

`set:html={string}` inyecta un string de HTML en un elemento, similar a la opción `el.innerHTML`.
**¡Astro no verifica automáticamente el valor!** Asegúrate que confías en el valor o verificalo manualmente antes de pasarlo al maquetado. Olvidar hacer esto te expondrá a ataques de [Cross Site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/).
```text
---const rawHTMLString = "Hola <strong>Mundo</strong>"---<h1>{rawHTMLString}</h1>  <!-- Resultado: <h1>Hola &lt;strong&gt;Mundo&lt;/strong&gt;</h1> --><h1 set:html={rawHTMLString} />  <!-- Resultado: <h1>Hola <strong>Mundo</strong></h1> -->
```

También puedes usar `set:html` en un `<Fragment>` para evitar agregar un elemento contenedor innecesario. Esto puede ser especialmente útil al obtener HTML de un CMS.
```text
---const cmsContent = await fetchHTMLFromMyCMS();---<Fragment set:html={cmsContent}>
```

`set:html={Promise<string>}` inyecta una cadena HTML en un elemento que está envuelto en una Promise.
Puede utilizarse para inyectar HTML almacenado externamente, como en una base de datos.
```text
---import api from '../db/api.js';---<article set:html={api.getArticle(Astro.props.id)}></article>
```

`set:html={Promise<Response>}` inyecta una [Respuesta](https://developer.mozilla.org/es/docs/Web/API/Response) en un elemento.
Esto es más útil cuando se usa `fetch()`. Por ejemplo, recuperar publicaciones antiguas de un anterior generador de sitios estáticos.
```text
<article set:html={fetch('http://example/old-posts/making-soup.html')}></article>
```

`set:html` se puede utilizar en cualquier etiqueta y no es necesario incluir HTML. Por ejemplo, puede utilizarse con [`JSON.stringify()`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify) en una etiqueta `<script>` para agregar un esquema [JSON-LD](https://json-ld.org/) a su página.
```text
<script type="application/ld+json" set:html={JSON.stringify({  "@context": "https://schema.org/",  "@type": "Person",  name: "Houston",  hasOccupation: {    "@type": "Occupation",    name: "Astronaut"  }})}/>
```

### `set:text` <a id="settext"></a>
[Sección titulada «set:text»](#settext)

`set:text={string}` inyecta un string de texto en un elemento, similar a `el.innerText`. A diferencia de `set:html`, Astro verifica automáticamente al valor `string` que se pasa.
Esto equivale a pasar una variable a una expresión de maquetado de forma directa (por ejemplo: `<div>{someText}</div>`) y, por lo tanto, esta directiva no se usa comúnmente.
## Directivas del cliente <a id="directivas-del-cliente"></a>
[Sección titulada «Directivas del cliente»](#directivas-del-cliente)

Estas directivas controlan cómo se hidratan los [componentes de framework](/es/guides/framework-components/) en la página.
De forma predeterminada, un componente de framework no está hidratado en el cliente. Si no se proporciona la directiva `client:*`, su HTML se representa en la página sin JavaScript.
Una directiva de cliente puede ser usada solamente en un componente de framework UI que sea directamente importado en un componente `.astro`. Las directivas de hidratación no son compatibles cuando se usan [etiquetas dinámicas](/es/reference/astro-syntax/#etiquetas-din%C3%A1micas) y [componentes personalizados pasados a través de la propiedad `components` (EN)](/es/guides/integrations-guide/mdx/#passing-components-to-mdx-content).
### `client:load` <a id="clientload"></a>
[Sección titulada «client:load»](#clientload)

- **Prioridad:** Alta
- **Útil para:** Elementos de la UI inmediatamente visibles que deben ser interactivos lo antes posible.

Carga e hidrata el JavaScript del componente inmediatamente al cargar la página.
```text
<BuyButton client:load />
```

### `client:idle` <a id="clientidle"></a>
[Sección titulada «client:idle»](#clientidle)

- **Prioridad:** Media
- **Útil para:** Elementos de UI de menor prioridad que no necesitan ser interactivos inmediatamente.

Carga e hidrata el componente JavaScript una vez que la página haya terminado con su carga inicial y se haya activado el evento `requestIdleCallback`. Si está en un navegador que no es compatible con [`requestIdleCallback`](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback), entonces se usará el evento [`load`](https://developer.mozilla.org/es/docs/Web/API/Window/load_event).
```text
<ShowHideButton client:idle />
```

#### `timeout` <a id="timeout"></a>
[Sección titulada «timeout»](#timeout)


	**Agregado en:**
	`astro@4.15.0`
El tiempo máximo de espera, en milisegundos, antes de hidratar el componente, incluso si la página aún no ha terminado su carga inicial.
Esto te permite pasar un valor para [la opción `timeout` desde la especificación de `requestIdleCallback()`](https://www.w3.org/TR/requestidlecallback/#the-requestidlecallback-method). Esto significa que puedes retrasar la hidratación de elementos de la interfaz de usuario de menor prioridad con más control, asegurando que tu elemento sea interactivo dentro de un período de tiempo determinado.
```text
<ShowHideButton client:idle={{timeout: 500}} />
```

### `client:visible` <a id="clientvisible"></a>
[Sección titulada «client:visible»](#clientvisible)

- **Prioridad:** Baja
- **Útil para:** Elementos de la interfaz de usuario de baja prioridad que se encuentran en la parte inferior de la página (“que no son visibles al usuario”) o que requieren tantos recursos para cargar que preferiría no cargarlos en absoluto si el usuario nunca vio el elemento.

Carga e hidrata el JavaScript del componente una vez que haya ingresado al viewport del usuario. Esto utiliza un `IntersectionObserver` internamente para realizar un seguimiento de la visibilidad.
```text
<HeavyImageCarousel client:visible />
```

#### `client:visible={{rootMargin}}` <a id="clientvisiblerootmargin"></a>
[Sección titulada «client:visible=\{\{rootMargin\}\}»](#clientvisiblerootmargin)


	**Agregado en:**
	`astro@4.1.0`
Opcionalmente, se puede pasar un valor para `rootMargin` al `IntersectionObserver` subyacente. Cuando se especifica `rootMargin`, el componente de JavaScript se hidratará cuando un margen especificado (en píxeles) alrededor del componente entre en el viewport, en lugar del propio componente.
```text
<HeavyImageCarousel client:visible={{rootMargin: "200px"}} />
```

Especificar un valor de `rootMargin` puede reducir los desplazamientos de diseño (CLS), permitir más tiempo para que un componente se hidrate en conexiones a internet más lentas y hacer que los componentes sean interactivos antes, mejorando la estabilidad y la capacidad de respuesta de la página.
### `client:media` <a id="clientmedia"></a>
[Sección titulada «client:media»](#clientmedia)

- **Prioridad:** Baja
- **Útil para:** Alternar las barras de navegación u otros elementos que solo deben mostrarse en ciertos tamaños de pantalla.

`client:media={string}` carga e hidrata el componente JavaScript una vez que se cumple una determinada media query de CSS.
```text
<SidebarToggle client:media="(max-width: 50em)" />
```

### `client:only` <a id="clientonly"></a>
[Sección titulada «client:only»](#clientonly)

`client:only={string}` **evita** la renderización del servidor HTML y solo se renderiza en el cliente. Actúa de manera similar a `client:load` en el sentido de que carga, procesa e hidrata el componente inmediatamente al cargar la página.
**¡Debes pasar el framework correcto al componente!** Debido a que Astro no ejecuta el componente durante su compilación/en el servidor, Astro no sabe qué framework usa el componente a menos que se lo indiques explícitamente.
```text
<SomeReactComponent client:only="react" /><SomePreactComponent client:only="preact" /><SomeSvelteComponent client:only="svelte" /><SomeVueComponent client:only="vue" /><SomeSolidComponent client:only="solid-js" /><SomeLitComponent client:only="lit" />
```

#### Mostrar contenido de carga <a id="mostrar-contenido-de-carga"></a>
[Sección titulada «Mostrar contenido de carga»](#mostrar-contenido-de-carga)

Para los componentes que se renderizan solo en el cliente, también es posible mostrar contenido alternativo mientras se están cargando. Usa `slot="fallback"` en cualquier elemento hijo para crear contenido que se mostrará solo hasta que tu componente en el cliente esté disponible:
```text
<ClientComponent client:only="vue">  <div slot="fallback">Cargando</div></ClientComponent>
```

### Directivas de cliente personalizadas <a id="directivas-de-cliente-personalizadas"></a>
[Sección titulada «Directivas de cliente personalizadas»](#directivas-de-cliente-personalizadas)

Desde Astro 2.6.0, las integraciones también pueden agregar directivas `client:*` personalizadas para cambiar cómo y cuándo se deben hidratar los componentes.
Consulta la [API `addClientDirective` (EN)](/es/reference/integrations-reference/#addclientdirective-option) para saber más sobre cómo crear una directiva de cliente personalizada.
## Directivas del Servidor <a id="directivas-del-servidor"></a>
[Sección titulada «Directivas del Servidor»](#directivas-del-servidor)

Estas directivas controlan cómo se renderizan los componentes tipo isla de servidor.
### `server:defer` <a id="serverdefer"></a>
[Sección titulada «server:defer»](#serverdefer)

La directiva `server:defer` transforma el componente en una isla de servidor, haciendo que se renderice bajo demanda, fuera del alcance del resto de la renderización de la página.
Consulta más sobre el uso de [componentes de isla de servidor (EN)](/es/guides/server-islands/).
```text
<Avatar server:defer />
```

## Directivas Script & Style <a id="directivas-script--style"></a>
[Sección titulada «Directivas Script & Style»](#directivas-script--style)

Estas directivas solo se pueden usar en etiquetas HTML `<script>` y `<style>`, para controlar cómo se manejan el JavaScript y CSS del lado del cliente en la página.
### `is:global` <a id="isglobal"></a>
[Sección titulada «is:global»](#isglobal)

De forma predeterminada, Astro aplica automáticamente las reglas CSS `<style>` localmente al componente. Puedes optar por no participar con este comportamiento con la directiva `is:global`.
`is:global` hace que el contenido de una etiqueta `<style>` se aplique globalmente en la página cuando el componente es incluido. Esto deshabilita el alcance local de CSS de Astro. Esto es equivalente a envolver todos los selectores dentro de una etiqueta `<style>` con `:global()`.
Puedes combinar `<style>` y `` <style is:global> `` juntos en el mismo componente para crear algunas reglas de estilo globales mientras mantienes la mayor parte del CSS con un alcance local dentro del componente de Astro.
Consulta la página [Estilos & CSS](/es/guides/styling/#estilos-globales) para obtener más detalles sobre cómo funcionan los estilos globales.
```text
<style is:global>  body a { color: red; }</style>
```

### `is:inline` <a id="isinline"></a>
[Sección titulada «is:inline»](#isinline)

De forma predeterminada, Astro procesará, optimizará y empaquetará cualquier etiqueta `<script>` y `<style>` que vea en la página. Puedes optar por evitar este comportamiento con la directiva `is:inline`.
`is:inline` le indica a Astro que deje la etiqueta `<script>` o `<style>` tal como está en el HTML final. Los contenidos no serán procesados, optimizados o agrupados. Esto limita algunas características de Astro, como importar un paquete npm o usar un lenguaje de compilación a CSS como Sass.
La directiva `is:inline` significa que las etiquetas `<style>` y `<script>`:
- No se empaquetarán como un archivo externo. Esto significa que [atributos tales como `defer`](https://es.javascript.info/script-async-defer) que controlan la carga de archivos externos, no tendrán efecto.
- No se deduplicarán: el elemento aparecerá tantas veces como se represente.
- No se resolverán sus referencias `import`/`@import`/`url()` en relación con el archivo `.astro`.
- Se renderizarán en el HTML final exactamente donde se crearon.
- Los estilos serán globales y no tendrán alcance local en el componente.

```text
<style is:inline>  /* inline: Las importaciones de paquetes relativos y npm no son compatibles. */  @import '/assets/some-public-styles.css';  span { color: green; }</style>
<script is:inline>  /* inline: Las importaciones de paquetes relativos y npm no son compatibles. */  console.log('Estoy inline aquí en el HTML generado.');</script>
```
Mira cómo funcionan los [scripts del lado del cliente](/es/guides/client-side-scripts/) en los componentes de Astro.

### `define:vars` <a id="definevars"></a>
[Sección titulada «define:vars»](#definevars)

`define:vars={...}` pueden pasar variables del servidor desde el frontmatter del componente a las etiquetas `<script>` o `<style>` del cliente. Cualquier variable de frontmatter *JSON-serializable* es compatible, incluyendo las `props` pasadas al componente a través de `Astro.props`. Los valores son serializados por medio de [`JSON.stringify()`](https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)
```text
---const foregroundColor = "rgb(221 243 228)";const backgroundColor = "rgb(24 121 78)";const message = "¡Astro es espectacular!";---<style define:vars={{ textColor: foregroundColor, backgroundColor }}>  h1 {    background-color: var(--backgroundColor);    color: var(--textColor);  }</style>
<script define:vars={{ message }}>  alert(message);</script>
```

## Directivas avanzadas <a id="directivas-avanzadas"></a>
[Sección titulada «Directivas avanzadas»](#directivas-avanzadas)

### `is:raw` <a id="israw"></a>
[Sección titulada «is:raw»](#israw)

`is:raw` indica al compilador de Astro que trate a cualquier elemento hijo de ese componente como texto. Esto significa que toda la sintaxis especial de maquetado de Astro se ignorará dentro de este componente.
Usado internamente por el componente `` <Markdown /> ``.
Por ejemplo, si tuvieras un componente Katex personalizado que convierte texto a HTML, podrías hacer que los usuarios hicieran esto:
```text
---import Katex from '../components/Katex.astro';---<Katex is:raw>Algunas {sintaxis} conflictivas aquí</Katex>
```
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