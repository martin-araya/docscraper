---
title: Переопределение компонентов | Starlight
source_url: https://starlight.astro.build/ru/guides/overriding-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:41.214724Z'
content_hash: 296d643e005e583f86849e3f2e6ff31bb01700dc8568fe9182c97fbef23f6401
breadcrumbs: []
parent: null
order: 487
license: null
---

# Переопределение компонентов <a id="_top"></a>

Пользовательский интерфейс и параметры конфигурации Starlight по умолчанию разработаны таким образом, чтобы быть гибкими и работать с разнообразным контентом. Большую часть внешнего вида Starlight по умолчанию можно настроить с помощью [CSS](/ru/guides/css-and-tailwind/) и [параметров конфигурации](/ru/guides/customization/).
Если вам нужно больше, чем возможно из коробки, Starlight поддерживает создание собственных пользовательских компонентов для расширения или переопределения (полной замены) компонентов по умолчанию.
## Когда переопределять <a id="когда-переопределять"></a>

Переопределение стандартных компонентов Starlight может быть полезно, когда:
- Вы хотите изменить внешний вид интерфейса Starlight, если это невозможно сделать с использованием [пользовательских CSS](/ru/guides/css-and-tailwind/).
- Вы хотите изменить поведение интерфейса Starlight.
- Вы хотите добавить какой-то дополнительный интерфейс наряду с существующим интерфейсом Starlight.

## Как выполнить переопределение <a id="как-выполнить-переопределение"></a>

1. Выберите компонент Starlight, который вы хотите переопределить.
Вы можете найти полный список компонентов в [Справочнике по переопределениям](/ru/reference/overrides/).

В этом примере будет переопределён компонент [`SocialIcons`](/ru/reference/overrides/#socialicons) в навигационной панели страницы.
2. Создайте компонент Astro для замены компонента Starlight.
В этом примере отображается ссылка для связи.

*src/components/EmailLink.astro*

```text
---const email = '[email protected]';---
<a href=`mailto:${email}`>Напишите мне</a>
```
3. Сообщите Starlight, что нужно использовать ваш компонент, указав его в параметре конфигурации [`components`](/ru/reference/configuration/#components) в `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Моя документация, с переопределением компонентов',      components: {        // Переопределение компонента `SocialIcons`.        SocialIcons: './src/components/EmailLink.astro',      },    }),  ],});
```

## Переиспользование встроенного компонента <a id="переиспользование-встроенного-компонента"></a>

Вы можете работать со стандартными UI-компонентами Starlight так же, как и со своими собственными: импортировать их и использовать в своих компонентах. Это позволяет вам сохранить весь интерфейс Starlight в рамках вашего дизайна, добавляя свой интерфейс рядом с ними.
Пример ниже показывает компонент, который отображает ссылку на электронную почту наряду со стандартным компонентом `SocialIcons`:
*src/components/EmailLink.astro*

```text
---import Default from '@astrojs/starlight/components/SocialIcons.astro';---
<a href="mailto:[email protected]"> Связаться с нами по электронной почте </a><Default><slot /></Default>
```

При рендеринге встроенного компонента внутри пользовательского компонента добавьте [`<slot />`](https://docs.astro.build/ru/basics/astro-components/#%D1%81%D0%BB%D0%BE%D1%82%D1%8B) внутрь компонента по умолчанию. Это гарантирует, что если компоненту переданы дочерние элементы, Astro будет знать, где их отобразить.
Если вы повторно используете компоненты [`PageFrame`](/ru/reference/overrides/#pageframe) или [`TwoColumnContent`](/ru/reference/overrides/#twocolumncontent), содержащие [именованные слоты](https://docs.astro.build/ru/basics/astro-components/#%D0%B8%D0%BC%D0%B5%D0%BD%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B%D0%B5-%D1%81%D0%BB%D0%BE%D1%82%D1%8B), вам также необходимо [перенести](https://docs.astro.build/ru/basics/astro-components/#%D0%BF%D0%B5%D1%80%D0%B5%D0%BD%D0%BE%D1%81-%D1%81%D0%BB%D0%BE%D1%82%D0%BE%D0%B2) эти слоты.
Ниже показан пользовательский компонент, который повторно использует компонент `TwoColumnContent`, содержащий дополнительный именованный слот `right-sidebar`, нуждающийся в переносе:
*src/components/CustomContent.astro*

```text
---import Default from '@astrojs/starlight/components/TwoColumnContent.astro';---
<Default>  <slot />  <slot name="right-sidebar" slot="right-sidebar" /></Default>
```

## Использование данных страницы <a id="использование-данных-страницы"></a>

При переопределении компонента Starlight вы можете получить доступ к глобальному объекту [`starlightRoute`](/ru/guides/route-data/), который содержит все данные для текущей страницы.
Это позволяет вам использовать эти значения для управления тем, как ваш компонент будет отображаться.
В следующем примере заменяющий компонент [`PageTitle`](/ru/reference/overrides/#pagetitle) отображает заголовок текущей страницы, установленный в метаданных контента:
*src/components/Title.astro*

```text
---const { title } = Astro.locals.starlightRoute.entry.data;---
<h1 id="_top">{title}</h1>
<style>  h1 {    font-family: 'Comic Sans';  }</style>
```

Узнайте больше обо всех доступных свойствах в [Справочнике по данным маршрута](/ru/reference/route-data/).
### Переопределение только на определённых страницах <a id="переопределение-только-на-определённых-страницах"></a>

Переопределение компонентов применяется ко всем страницам. Тем не менее, вы можете осуществлять условную отрисовку, используя значения из `starlightRoute`, чтобы определить, когда показывать ваш интерфейс, когда показывать интерфейс Starlight, или даже когда показывать что-то совершенно другое.
В следующем примере компонент, переопределяющий [`Footer`](/ru/reference/overrides/#footer) от Starlight, отображает надпись «Создано с помощью Starlight 🌟» только на главной странице, а на всех остальных страницах показывает футер по умолчанию:
*src/components/ConditionalFooter.astro*

```text
---import Default from '@astrojs/starlight/components/Footer.astro';
const isHomepage = Astro.locals.starlightRoute.id === '';---
{isHomepage ? (  <footer>Создано с помощью Starlight 🌟</footer>) : (  <Default><slot /></Default>)}
```

Узнайте больше об отрисовке по условию в руководстве [Синтаксис Astro](https://docs.astro.build/ru/basics/astro-syntax/#%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-html).