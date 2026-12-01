---
title: Fetching de datos | Docs
source_url: https://docs.astro.build/es/guides/data-fetching
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.439259Z'
content_hash: 7b7448cc2478db0206751324ac90fa957ca12f37eb05c5ff9c72d67a4c39bd91
breadcrumbs: []
parent: null
order: 64
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.439259+00:00'
---

# Fetching de datos <a id="_top"></a>

Los archivos `.astro` pueden obtener datos remotos para ayudarte a generar tus páginas.
## `fetch()` en Astro <a id="fetch-en-astro"></a>
[Sección titulada «fetch() en Astro»](#fetch-en-astro)

Todos los [componentes de Astro](/es/basics/astro-components/) tienen acceso a la [función global `fetch()`](https://developer.mozilla.org/es/docs/Web/API/Window/fetch) en su script de componente para hacer peticiones HTTP a APIs usando la URL completa (p.ej., `https://example.com/api`).
Adicionalmente, puedes construir una URL a las páginas y endpoints de tu proyecto que se renderizan bajo demanda en el servidor utilizando [`` new URL("/api", Astro.url) `` (EN)](/es/reference/api-reference/#url).
Esta llamada a fetch será ejecutada en el momento de la compilación, y los datos estarán disponibles para la plantilla del componente para generar HTML dinámico. Si el modo [SSR](/es/guides/on-demand-rendering/) está habilitado, cualquier llamada a fetch será ejecutada en tiempo de ejecución.
💡 Aprovecha el [**top-level `await`**](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await#top_level_await) dentro del script del componente de Astro.
💡 Puedes pasar los datos obtenidos a los componentes de Astro u otros UI frameworks, como props.
*src/components/User.astro*

```text
---import Contact from "../components/Contact.jsx";import Location from "../components/Location.astro";
const response = await fetch("https://randomuser.me/api/");const data = await response.json();const randomUser = data.results[0];---<!-- Los datos obtenidos durante la compilación pueden renderizarse en HTML --><h1>User</h1><h2>{randomUser.name.first} {randomUser.name.last}</h2>
<!-- Los datos obtenidos durante la compilación pueden pasarse a los componentes como props --><Contact client:load email={randomUser.email} /><Location city={randomUser.location.city} />
```

## `fetch()` en componentes de framework <a id="fetch-en-componentes-de-framework"></a>
[Sección titulada «fetch() en componentes de framework»](#fetch-en-componentes-de-framework)

La función `fetch()`también está disponible globalmente para cualquier [componente de framework](/es/guides/framework-components/):
*src/components/Movies.tsx*

```tsx
import type { FunctionalComponent } from 'preact';
const data = await fetch('https://example.com/movies.json').then((response) => response.json());
// Los componentes que se renderizan en tiempo de compilación también imprimen en la CLI.// Cuando se renderizan con una directiva `client:*`, también imprimen en la consola del navegador.console.log(data);
const Movies: FunctionalComponent = () => {  // Mostrar el resultado en la página  return <div>{JSON.stringify(data)}</div>;};
export default Movies;
```

## Consultas en GraphQL <a id="consultas-en-graphql"></a>
[Sección titulada «Consultas en GraphQL»](#consultas-en-graphql)

Astro también puede usar `fetch()` para consultar un servidor GraphQL con cualquier consulta GraphQL válida.
*src/components/Film.astro*

```text
---const response = await fetch(  "https://swapi-graphql.netlify.app/.netlify/functions/index",  {    method: "POST",    headers: { "Content-Type": "application/json" },    body: JSON.stringify({      query: `        query getFilm ($id:ID!) {          film(id: $id) {            title            releaseDate          }        }      `,      variables: {        id: "ZmlsbXM6MQ==",      },    }),  });

const json = await response.json();const { film } = json.data;---<h1>Obteniendo información sobre Star Wars: A New Hope</h1><h2>Título: {film.title}</h2><p>Año: {film.releaseDate}</p>
```

## Fetching de datos desde un Headless CMS <a id="fetching-de-datos-desde-un-headless-cms"></a>
[Sección titulada «Fetching de datos desde un Headless CMS»](#fetching-de-datos-desde-un-headless-cms)

Los componentes de Astro pueden obtener datos de tu CMS favorito y luego renderizarlos como contenido de tu página. Usando [rutas dinámicas](/es/guides/routing/#rutas-din%C3%A1micas), los componentes incluso pueden generar páginas basadas en el contenido de tu CMS.
Consulta nuestras [Guías de CMS](/es/guides/cms/) para obtener más detalles sobre cómo integrar Astro con un headless CMS, incluyendo Storyblok, Contentful y WordPress.
## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Creando una app fullstack con Astro + GraphQL](https://robkendal.co.uk/blog/how-to-build-astro-site-with-graphql/)
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)