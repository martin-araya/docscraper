---
title: Overriding Components | Starlight
source_url: https://starlight.astro.build/it/guides/overriding-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.285233Z'
content_hash: 4c92dbeb7634f10576edea21d137df09079a40cb4358178b311aa9971a00a50c
breadcrumbs: []
parent: null
order: 296
license: null
---

# Overriding Components <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
Starlight’s default UI and configuration options are designed to be flexible and work for a range of content. Much of Starlight’s default appearance can be customized with [CSS](/guides/css-and-tailwind/) and [configuration options](/guides/customization/).
When you need more than what’s possible out of the box, Starlight supports building your own custom components to extend or override (completely replace) its default components.
## When to override <a id="when-to-override"></a>

Overriding Starlight’s default components can be useful when:
- You want to change how a part of Starlight’s UI looks in a way not possible with [custom CSS](/guides/css-and-tailwind/).
- You want to change how a part of Starlight’s UI behaves.
- You want to add some additional UI alongside Starlight’s existing UI.

## How to override <a id="how-to-override"></a>

1. Choose the Starlight component you want to override.
You can find a full list of components in the [Overrides Reference](/reference/overrides/).

This example will override Starlight’s [`SocialIcons`](/reference/overrides/#socialicons) component in the page nav bar.
2. Create an Astro component to replace the Starlight component with.
This example renders a contact link.

*src/components/EmailLink.astro*

```text
---const email = '[email protected]';---
<a href=`mailto:${email}`>E-mail Me</a>
```
3. Tell Starlight to use your custom component in the [`components`](/reference/configuration/#components) configuration option in `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs with Overrides',      components: {        // Override the default `SocialIcons` component.        SocialIcons: './src/components/EmailLink.astro',      },    }),  ],});
```

## Reuse a built-in component <a id="reuse-a-built-in-component"></a>

You can build with Starlight’s default UI components just as you would with your own: importing and rendering them in your own custom components. This allows you to keep all of Starlight’s basic UI within your design, while adding extra UI alongside them.
The example below shows a custom component that renders an e-mail link along with the default `SocialIcons` component:
*src/components/EmailLink.astro*

```text
---import Default from '@astrojs/starlight/components/SocialIcons.astro';---
<a href="mailto:[email protected]">E-mail Me</a><Default><slot /></Default>
```

When rendering a built-in component inside a custom component add a [`<slot />`](https://docs.astro.build/en/basics/astro-components/#slots) inside the default component. This makes sure that if the component is passed any child elements, Astro knows where to render them.
If you are reusing the [`PageFrame`](/reference/overrides/#pageframe) or [`TwoColumnContent`](/reference/overrides/#twocolumncontent) components which contain [named slots](https://docs.astro.build/en/basics/astro-components/#named-slots), you also need to [transfer](https://docs.astro.build/en/basics/astro-components/#transferring-slots) these slots as well.
The example below shows a custom component that reuses the `TwoColumnContent` component which contains an additional `right-sidebar` named slot that needs to be transferred:
*src/components/CustomContent.astro*

```text
---import Default from '@astrojs/starlight/components/TwoColumnContent.astro';---
<Default>  <slot />  <slot name="right-sidebar" slot="right-sidebar" /></Default>
```

## Use page data <a id="use-page-data"></a>

When overriding a Starlight component, you can access the global [`starlightRoute` object](/guides/route-data/) containing all the data for the current page.
This allows you to use these values to control how your component template renders.
In the following example, a replacement [`PageTitle`](/reference/overrides/#pagetitle) component displays the current page’s title as set in the content’s frontmatter:
*src/components/Title.astro*

```text
---const { title } = Astro.locals.starlightRoute.entry.data;---
<h1 id="_top">{title}</h1>
<style>  h1 {    font-family: 'Comic Sans';  }</style>
```

Learn more about all the available properties in the [Route Data Reference](/reference/route-data/).
### Only override on specific pages <a id="only-override-on-specific-pages"></a>

Component overrides apply to all pages. However, you can conditionally render using values from `starlightRoute` to determine when to show your custom UI, when to show Starlight’s default UI, or even when to show something entirely different.
In the following example, a component overriding Starlight’s [`Footer`](/reference/overrides/#footer-1) displays “Built with Starlight 🌟” on the homepage only, and otherwise shows the default footer on all other pages:
*src/components/ConditionalFooter.astro*

```text
---import Default from '@astrojs/starlight/components/Footer.astro';
const isHomepage = Astro.locals.starlightRoute.id === '';---
{isHomepage ? (  <footer>Built with Starlight 🌟</footer>) : (  <Default><slot /></Default>)}
```

Learn more about conditional rendering in [Astro’s Template Syntax guide](https://docs.astro.build/en/basics/astro-syntax/#dynamic-html).