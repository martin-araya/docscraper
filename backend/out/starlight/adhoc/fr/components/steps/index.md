---
title: Étapes | Starlight
source_url: https://starlight.astro.build/fr/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:27.448093Z'
content_hash: 2fa662c683bc75144a9753a8c5c7abae0a869fdd3e9b824187bd5af9d7c0516a
breadcrumbs: []
parent: null
order: 168
license: null
---

# Étapes <a id="_top"></a>

Pour mettre en forme une liste numérotée de tâches et créer des guides étape par étape, utilisez le composant `<Steps>`.
*Aperçu*

1. Créez un nouveau projet Starlight :
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. Écrivez votre première page de documentation.

## Importation <a id="importation"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Utilisez le composant `<Steps>` pour mettre en forme des listes numérotées de tâches.
Celui-ci est utile pour des guides étape par étape plus complexes où chaque étape doit être clairement mise en évidence.
Entourez une liste ordonnée standard Markdown avec le composant `<Steps>`.
Toute la syntaxe Markdown habituelle est utilisable à l’intérieur de `<Steps>`.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. Importez le composant dans votre fichier MDX :
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Entourez les éléments de votre liste ordonnée avec `<Steps>`.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. Importez le composant dans votre fichier MDX :
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Entourez les éléments de votre liste ordonnée avec `<Steps>`.
{% /steps %}
```
*Aperçu*

1. Importez le composant dans votre fichier MDX :

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Entourez les éléments de votre liste ordonnée avec `<Steps>`.

## Props de `<Steps>` <a id="props-de-steps"></a>

**Implémentation :** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
Le composant `<Steps>` n’accepte pas de props.