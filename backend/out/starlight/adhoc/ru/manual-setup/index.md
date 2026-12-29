---
title: Установка вручную | Starlight
source_url: https://starlight.astro.build/ru/manual-setup
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:34.171083Z'
content_hash: ec0df21797fadbd69cb6845d5e1066b9e73a91aa8f83adb13efc31402b4bc778
breadcrumbs: []
parent: null
order: 493
license: null
---

# Установка вручную <a id="_top"></a>

Самый быстрый способ создать новый сайт на Starlight - использовать `create astro`, как показано во [введении](/ru/getting-started/#%D1%81%D0%BE%D0%B7%D0%B4%D0%B0%D0%BD%D0%B8%D0%B5-%D0%BD%D0%BE%D0%B2%D0%BE%D0%B3%D0%BE-%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%B0).
Если вы хотите добавить Starlight к существующему проекту Astro, это руководство расскажет, как это сделать.
## Настройка Starlight <a id="настройка-starlight"></a>

Для работы по этому руководству вам понадобится [существующий проект на Astro](https://docs.astro.build/ru/install-and-setup/).
### Интеграция Starlight <a id="интеграция-starlight"></a>

Starlight является [интеграцией Astro](https://docs.astro.build/ru/guides/integrations-guide/). Добавьте её на ваш сайт, запустив команду `astro add` в корневой директории вашего проекта:
<!-- tab: npm -->

```sh
npx astro add starlight
```
<!-- tab: pnpm -->

```sh
pnpm astro add starlight
```
<!-- tab: Yarn -->

```sh
yarn astro add starlight
```

Это установит необходимые зависимости и добавит Starlight в массив `integrations` в конфигурационном файле Astro.
### Настройка интеграции <a id="настройка-интеграции"></a>

Интеграция Starlight настраивается в вашем файле `astro.config.mjs`.
Добавьте `title`, чтобы начать:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Мой замечательный сайт с документацией',    }),  ],});
```

Найдите все доступные параметры в [справочнике конфигурации Starlight](/ru/reference/configuration/).
### Настройка коллекций контента <a id="настройка-коллекций-контента"></a>

Starlight создан на основе [коллекций контента](https://docs.astro.build/ru/guides/content-collections/) Astro, которые настраиваются в файле `src/content.config.ts`.
Создайте или обновите файл конфигурации контента, добавив коллекцию `docs`, которая использует схемы [`docsLoader`](/ru/reference/configuration/#docsloader) и [`docsSchema`](/ru/reference/configuration/#docsschema): от Starlight:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Starlight также поддерживает флаг [`legacy.collectionsBackwardsCompat`](https://docs.astro.build/ru/reference/legacy-flags/#collectionsbackwardscompat), который сохраняет некоторые устаревшие возможности коллекций контента из версии 4.
Это полезно, если у вас уже есть существующий проект на Astro и в данный момент нет возможности внести изменения в коллекции, чтобы перейти на API Content Layer, появившийся в версии 5.0.
### Добавление контента <a id="добавление-контента"></a>

Starlight настроен, и пришло время добавить контент!
Создайте директорию `src/content/docs/` и начните с добавления файла `index.md`.
Это будет главной страницей вашего нового сайта:
*src/content/docs/index.md*

```md
---title: Моя документацияdescription: Узнайте больше о моем проекте на этом сайте с документацией, созданном с помощью Starlight.---
Добро пожаловать в мой проект!
```

Starlight использует маршрутизацию на основе файлов, что означает, что каждый файл Markdown, MDX или Markdoc в `src/content/docs/` становится страницей на вашем сайте. Метаданные в начале файла (например, поля `title` и `description` в приведённом выше примере) могут изменить отображение страниц.
Посмотрите все доступные параметры в [справочнике по метаданным](/ru/reference/frontmatter/).
## Советы для существующих сайтов <a id="советы-для-существующих-сайтов"></a>

Если у вас уже есть существующий проект Astro, вы можете использовать Starlight, чтобы быстро добавить раздел с документацией на ваш сайт.
### Использование Starlight с подкаталогами <a id="использование-starlight-с-подкаталогами"></a>

Чтобы добавить все страницы Starlight по подкаталогу, поместите всё содержимое ваших документов в подкаталог `src/content/docs/`.
Например, если все страницы Starlight должны начинаться с `/guides/`, добавьте свой контент в каталог `src/content/docs/guides/`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> ****guides/****

        - guide.md
        - index.md
  - 

> **pages/**

    - …
- astro.config.mjs

В будущем мы планируем улучшить такой вариант использования путей, чтобы избежать необходимости в лишнем вложенном каталоге в `src/content/docs/`.
### Использование Starlight с SSR <a id="использование-starlight-с-ssr"></a>

Чтобы включить SSR, следуйте руководству [Адаптеры рендеринга по требованию](https://docs.astro.build/ru/guides/on-demand-rendering/) в документации Astro, для добавления серверного адаптера в ваш проект Starlight.
Страницы документации, создаваемые Starlight, по умолчанию предварительно отрисовываются независимо от режима вывода вашего проекта. Для отключения предварительного рендеринга страниц установите для [параметра `prerender`](/ru/reference/configuration/#prerender) значение `false`.