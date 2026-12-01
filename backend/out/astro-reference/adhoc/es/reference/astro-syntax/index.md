---
title: Referencia de expresiones de plantilla | Docs
source_url: https://docs.astro.build/es/reference/astro-syntax
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.416705Z'
content_hash: 2dc884267bcea867f504acc4422b5593426402208740928ff82f3f10329eeaa3
breadcrumbs: []
parent: null
order: 2
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.416705+00:00'
---

# Referencia de expresiones de plantilla <a id="_top"></a>

La sintaxis de los componentes Astro es un superconjunto de HTML. Se diseñó para que resultara familiar a cualquier persona con experiencia escribiendo HTML o JSX, y añade compatibilidad para incluir componentes y expresiones de JavaScript.
## Expresiones similares a JSX <a id="expresiones-similares-a-jsx"></a>
[Sección titulada «Expresiones similares a JSX»](#expresiones-similares-a-jsx)

Puedes definir variables JavaScript locales dentro del script del componente frontmatter entre las dos separadores de código (`---`) de un componente Astro. A continuación, puedes inyectar estas variables en la plantilla HTML del componente usando expresiones similares a JSX.
### Variables <a id="variables"></a>
[Sección titulada «Variables»](#variables)

Las variables locales pueden añadirse al HTML usando la sintaxis de llaves:
*src/components/Variables.astro*

```text
---const nombre = 'Astro';---<div>  <h1>¡Hola {nombre}!</h1>  <!-- Sale como <h1>¡Hola Astro!</h1> --></div>
```

### Atributos dinámicos <a id="atributos-dinámicos"></a>
[Sección titulada «Atributos dinámicos»](#atributos-dinámicos)

Las variables locales pueden usarse entre llaves para pasar valores de atributos tanto a elementos HTML como a componentes:
*src/components/DynamicAttributes.astro*

```text
---import MyComponent from './MyComponent.astro';const nombre = 'Astro';---<h1 class={nombre}>Se admiten expresiones de atributos</h1>
<MyComponent templateLiteralNameAttribute={`MiNombreEs${nombre}`} />
```

### HTML Dinamico <a id="html-dinamico"></a>
[Sección titulada «HTML Dinamico»](#html-dinamico)

Las variables locales pueden usarse en funciones similares a JSX para producir elementos HTML generados dinámicamente:
*src/components/DynamicHtml.astro*

```text
---const items = ['Perro', 'Gato', 'Ornitorrinco'];---<ul>  {items.map((item) => (    <li>{item}</li>  ))}</ul>
```

Astro puede mostrar HTML condicionalmente usando operadores lógicos JSX y expresiones ternarias.
*src/components/ConditionalHtml.astro*

```text
---const visible = true;---{visible && <p>¡Muéstramelo!</p>}
{visible ? <p>¡Muéstramelo!</p> : <p>¡Si no, muéstramelo!</p>}
```

### Etiquetas dinámicas <a id="etiquetas-dinámicas"></a>
[Sección titulada «Etiquetas dinámicas»](#etiquetas-dinámicas)

También puedes usar etiquetas dinámicas asignando un nombre de etiqueta HTML a una variable o reasignando la importación de un componente:
*src/components/DynamicTags.astro*

```text
---import MyComponent from './MyComponent.astro';const Element = 'div'const Component = MyComponent;---<Element>¡Hola!</Element> <!-- se representa como <div>¡Hola!</div> --><Component /> <!-- se representa como <MyComponent /> -->
```

Al usar etiquetas dinámicas:
- **Los nombres de las variables deben ir en mayúsculas.** Por ejemplo, usa `Elemento`, no `elemento`. De lo contrario, Astro intentará representar el nombre de la variable como una etiqueta HTML literal.
- **No se admiten directivas de hidratación.** Cuando se usan las [directivas `client:*` de hidratación](/es/guides/framework-components/#hidrataci%C3%B3n-de-componentes-interactivos), Astro necesita saber qué componentes empaquetar para producción, y el patrón de etiquetas dinámicas impide que esto funcione.
- **La [directiva define:vars](/es/reference/directives-reference/#definevars) no está soportada.** Si no puedes envolver los hijos con un elemento adicional (por ejemplo, `<div>`), entonces puedes añadir manualmente un `` style={`--myVar:${value}`} `` a tu Elemento.

### Fragmentos <a id="fragmentos"></a>
[Sección titulada «Fragmentos»](#fragmentos)

Astro soporta la notación `` <> </> `` y también ofrece un componente integrado `` <Fragment /> ``. Este componente puede resultar útil para evitar elementos de envoltura al añadir [directivas `set:*`](/es/reference/directives-reference/#sethtml) para insertar una cadena de texto HTML.
En el siguiente ejemplo se renderiza el texto de un párrafo usando el componente `` <Fragment /> ``:
*src/components/SetHtml.astro*

```text
---const htmlString = '<p>Contenido HTML sin procesar</p>';---<Fragment set:html={htmlString} />
```

### Diferencias entre Astro y JSX <a id="diferencias-entre-astro-y-jsx"></a>
[Sección titulada «Diferencias entre Astro y JSX»](#diferencias-entre-astro-y-jsx)

La sintaxis de los componentes de Astro es un superconjunto de HTML. Se ha diseñado para que resulte familiar a cualquier persona con experiencia en HTML o JSX, pero hay un par de diferencias clave entre los archivos `.astro` y JSX.
#### Atributos <a id="atributos"></a>
[Sección titulada «Atributos»](#atributos)

En Astro, se puede usar el formato estándar `kebab-case` para todos los atributos HTML en lugar del `camelCase` usado en JSX. Esto funciona incluso para `class`, que no está soportado por React.
*ejemplo.astro*

```jsx
<div className="box" dataValue="3" /><div class="box" data-value="3" />
```

#### Elementos múltiples <a id="elementos-múltiples"></a>
[Sección titulada «Elementos múltiples»](#elementos-múltiples)

Una plantilla de componente en Astro puede renderizar múltiples elementos sin necesidad de envolver todo en un solo `<div>` o `<>`, a diferencia de JavaScript o JSX.
*src/components/RootElements.astro*

```text
---// Una plantilla con múltiples elementos---<p>No es necesario envolver los elementos en un único elemento contenedor.</p><p>Astro admite múltiples elementos raíz en una plantilla.</p>
```

#### Comentarios <a id="comentarios"></a>
[Sección titulada «Comentarios»](#comentarios)

En Astro, puedes utilizar comentarios HTML estándar o comentarios de estilo JavaScript.
*ejemplo.astro*

```text
------<!-- La sintaxis de los comentarios HTML es válida en los archivos .astro -->{/* La sintaxis de los comentarios JS también es válida */}
```

## Utilidades de componentes <a id="utilidades-de-componentes"></a>
[Sección titulada «Utilidades de componentes»](#utilidades-de-componentes)

### `Astro.slots` <a id="astroslots"></a>
[Sección titulada «Astro.slots»](#astroslots)

`Astro.slots` contiene funciones de utilidad para modificar los elementos hijo ubicados en slots de un componente Astro.
#### `Astro.slots.has()` <a id="astroslotshas"></a>
[Sección titulada «Astro.slots.has()»](#astroslotshas)

**Tipo:** `` (slotName: string) => boolean ``
Puedes comprobar si existe contenido para un nombre de slot concreto con `Astro.slots.has()`. Esto puede resultar útil cuando quieras envolver el contenido de un slot, pero solo quieres renderizar los elementos de envoltura cuando se esté usando dicho slot.
*src/pages/index.astro*

```text
------<slot />
{Astro.slots.has('more') && (  <aside>    <h2>Más</h2>    <slot name="more" />  </aside>)}
```

#### `Astro.slots.render()` <a id="astroslotsrender"></a>
[Sección titulada «Astro.slots.render()»](#astroslotsrender)

**Tipo:** `` (slotName: string, args?: any[]) => Promise<string> ``
Puedes renderizar de forma asíncrona el contenido de un slot en una cadena de texto HTML utilizando `Astro.slots.render()`.
```text
---const html = await Astro.slots.render('default');---<Fragment set:html={html} />
```

`Astro.slots.render()` admite, de forma opcional, un segundo argumento: una lista de parámetros que se pasarán a cualquier función hija. Esto puede resultar útil para componentes de utilidad personalizados.
Por ejemplo, este componente `` <Shout /> `` convierte su propiedad `message` a mayúsculas y la pasa al slot predeterminado:
*src/components/Shout.astro*

```text
---const message = Astro.props.message.toUpperCase();let html = '';if (Astro.slots.has('default')) {  html = await Astro.slots.render('default', [message]);}---<Fragment set:html={html} />
```

Una función callback pasada como elemento hijo de `` <Shout /> `` recibirá el parámetro `message` en mayúsculas:
*src/pages/index.astro*

```text
---import Shout from '../components/Shout.astro';---<Shout message="¡ranuras!">  {(message: string) => <div>{message}</div>}</Shout>
<!-- Se renderiza como <div>¡RANURAS!</div> -->
```

Las funciones callback se pueden pasar a slots con nombre dentro de una etiqueta de elemento HTML de envoltura mediante el atributo `slot`. Este elemento solo se utiliza para transferir la función callback a un slot con nombre y no se mostrará en la página.
```text
<Shout message="¡ranuras!">  <fragment slot="message">    {(message: string) => <div>{message}</div>}  </fragment></Shout>
```

Usa un elemento HTML estándar como etiqueta contenedora o cualquier etiqueta en minúsculas (p. ej., `<fragment>` en lugar de `` <Fragment /> ``) que no se interprete como un componente. No uses el elemento HTML `<slot>`, ya que se interpretará como un slot de Astro.
### `Astro.self` <a id="astroself"></a>
[Sección titulada «Astro.self»](#astroself)

`Astro.self` permite llamar a los componentes Astro de forma recursiva. Este comportamiento te permite renderizar un componente Astro desde su propio interior usando `<Astro.self>` en la plantilla del componente. Esto puede resultar útil para iterar sobre grandes almacenes de datos y estructuras de datos anidadas.
*src/components/NestedList.astro*

```text
---type Props = {  items: (string | string[])[];};const { items } = Astro.props;---
<ul class="lista-anidada">  {    items.map((item) => (      <li>        {/* Si hay una estructura de datos anidada, mostramos `<Astro.self>` */}        {/* y se pueden pasar propiedades mediante la llamada recursiva */}        {Array.isArray(item) ? <Astro.self items={item} /> : item}      </li>    ))  }</ul>
```

Este componente se podría usar así:
```text
---import NestedList from './NestedList.astro';---<NestedList items={['A', ['B', 'C'], 'D']} />
```

Y se rendezaría en HTML así:
```html
<ul class="lista-anidada">  <li>A</li>  <li>    <ul class="lista-anidada">      <li>B</li>      <li>C</li>    </ul>  </li>  <li>D</li></ul>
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