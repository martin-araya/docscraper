---
title: Using Components | Starlight
source_url: https://starlight.astro.build/it/components/using-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:42.352886Z'
content_hash: aaa8cc7857a7ecff21abed2f3bed9efc4ba3acab505024e59edf8f7bbf70b508
breadcrumbs: []
parent: null
order: 289
license: null
---

# Using Components <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
Components let you easily reuse a piece of UI or styling consistently.
Examples might include a link card or a YouTube embed.
Starlight supports the use of components in [MDX](https://mdxjs.com/) and [Markdoc](https://markdoc.dev/) files and provides some common components for you to use.
[Learn more about building components in the Astro Docs](https://docs.astro.build/en/basics/astro-components/).
## Using a component in MDX <a id="using-a-component-in-mdx"></a>

You can use a component by importing it into your MDX file and then rendering it as a JSX tag.
These look like HTML tags but start with an uppercase letter matching the name in your `import` statement:
*src/content/docs/example.mdx*

```text
---title: Welcome to my docs---
import { Icon } from '@astrojs/starlight/components';import CustomCard from '../../components/CustomCard.astro';
<Icon name="open-book" />
<CustomCard>Components can also contain **nested content**.</CustomCard>
```

Because Starlight is powered by Astro, you can add support for components built with any [supported UI framework (React, Preact, Svelte, Vue, Solid, and Alpine)](https://docs.astro.build/en/guides/framework-components/) in your MDX files.
Learn more about [using components in MDX](https://docs.astro.build/en/guides/integrations-guide/mdx/#using-components-in-mdx) in the Astro docs.
## Using a component in Markdoc <a id="using-a-component-in-markdoc"></a>

Add support for authoring content in Markdoc by following our [Markdoc set-up guide](/guides/authoring-content/#markdoc).
Using the Starlight Markdoc preset, you can use Starlight’s built-in components with Markdoc’s `{% %}` tag syntax.
Unlike MDX, components in Markdoc do not need to be imported.
The following example renders Starlight’s [card component](/components/cards/) in a Markdoc file:
*src/content/docs/example.mdoc*

```text
---title: Welcome to my docs---
{% card title="Stars" icon="star" %}Sirius, Vega, Betelgeuse{% /card %}
```

See the [Astro Markdoc integration documentation](https://docs.astro.build/en/guides/integrations-guide/markdoc/#render-components) for more information on how to use components in Markdoc files.
## Built-in components <a id="built-in-components"></a>

Starlight provides built-in components for common documentation use cases.
These components are available from the `@astrojs/starlight/components` package in MDX files and from the [Starlight Markdoc preset](/guides/authoring-content/#markdoc) in Markdoc files.
See the sidebar for a list of available components and how to use them.
## Compatibility with Starlight’s styles <a id="compatibility-with-starlights-styles"></a>

Starlight applies default styling to your Markdown content, for example, adding margin between elements.
If these styles conflict with your component’s appearance, set the `not-content` class on your component to disable them.
*src/components/Example.astro*

```text
<div class="not-content">  <p>Not impacted by Starlight’s default content styling.</p></div>
```

## Component props <a id="component-props"></a>

Use the [`ComponentProps`](https://docs.astro.build/en/guides/typescript/#componentprops-type) type from `astro/types` to reference the `Props` accepted by a component even if they are not exported by the component itself.
This can be helpful when wrapping or extending an existing component.
The following example uses `ComponentProps` to get the type of the props accepted by Starlight’s built-in `Badge` component:
*src/components/Example.astro*

```text
---import type { ComponentProps } from 'astro/types';import { Badge } from '@astrojs/starlight/components';
type BadgeProps = ComponentProps<typeof Badge>;---
```