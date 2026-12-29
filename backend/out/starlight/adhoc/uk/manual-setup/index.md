---
title: Ручне налаштування | Starlight
source_url: https://starlight.astro.build/uk/manual-setup
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:50.687850Z'
content_hash: 8389c779a8f6e4ab091dff5a68cd05336e3299632f56f0f7dea9b30a0174184f
breadcrumbs: []
parent: null
order: 565
license: null
---

# Ручне налаштування <a id="_top"></a>

Найшвидший спосіб створити новий сайт Starlight - це скористатися командою `create astro` як показано у [Вступі](/uk/getting-started/#%D1%81%D1%82%D0%B2%D0%BE%D1%80%D1%96%D1%82%D1%8C-%D0%BD%D0%BE%D0%B2%D0%B8%D0%B9-%D0%BF%D1%80%D0%BE%D1%94%D0%BA%D1%82).
Якщо ви хочете додати Starlight до існуючого проекту Astro, цей посібник пояснить як.
## Налаштування Starlight <a id="налаштування-starlight"></a>

Щоб слідувати цьому посібнику, вам знадобиться існуючий проєкт Astro.
### Додайте інтеґрацію Starlight <a id="додайте-інтеґрацію-starlight"></a>

Starlight є [інтеґрацією Astro](https://docs.astro.build/en/guides/integrations-guide/). Додайте її до свого сайту, виконавши команду `astro add` у кореневій директорії вашого проєкту:
<!-- tab: npm -->
`sh npx astro add starlight`
<!-- tab: pnpm -->
`sh pnpm astro add starlight`
<!-- tab: Yarn -->
`sh yarn astro add starlight`

Це встановить необхідні залежності та додасть Starlight до масиву integrations у вашому конфіґураційному файлі Astro.
### Налаштуйте інтеґрацію <a id="налаштуйте-інтеґрацію"></a>

Інтеґрація Starlight налаштовується у файлі `astro.config.mjs`.
Додайте `title`, щоб почати:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Мій чудовий сайт документації',    }),  ],});
```

Знайдіть усі доступні параметри в [документації з налаштування Starlight](/uk/reference/configuration/).
### Налаштуйте колекції контенту <a id="налаштуйте-колекції-контенту"></a>

Starlight побудований поверх [колекцій вмісту](https://docs.astro.build/en/guides/content-collections/) в Astro, які налаштовуються в файлі `src/content/config.ts`.
Створіть або оновіть файл конфіґурації вмісту, додавши колекцію `docs`, яка використовує `docsSchema` від Starlight:
*src/content/config.ts*

```js
import { defineCollection } from 'astro:content';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ schema: docsSchema() }),};
```

### Додайте вміст <a id="додайте-вміст"></a>

Starlight тепер налаштовано, і час додати трохи вмісту!
Створіть директорію `src/content/docs/` і почніть з додавання файлу `index.md`.
Це буде домашня сторінка вашого нового сайту:
*src/content/docs/index.md*

```md
---title: Моя документаціяdescription: Дізнайтеся більше про мій проєкт на цьому сайті документації, створеному за допомогою Starlight.---
Ласкаво просимо до мого проєкту!
```

Starlight використовує маршрутизацію на основі файлів, що означає, що кожен файл Markdown, MDX або Markdoc у `src/content/docs/` стане сторінкою на вашому сайті. Метадані Frontmatter (поля `title` і `description` в наведеному вище прикладі) можуть змінити спосіб відображення кожної сторінки.
Перегляньте всі доступні параметри в [документації frontmatter](/uk/reference/frontmatter/).
## Поради щодо існуючих сайтів <a id="поради-щодо-існуючих-сайтів"></a>

Якщо у вас вже є існуючий проект Astro, ви можете використовувати Starlight для швидкого додавання розділу документації на ваш сайт.
### Використання Starlight з підшляхами <a id="використання-starlight-з-підшляхами"></a>

Щоб додати всі сторінки Starlight в підшлях, розмістіть весь свій вміст в підкаталозі `src/content/docs/`.
Наприклад, якщо Starlight сторінки повинні всі починатися з `/guides/`, додайте свій вміст в `src/content/docs/guides/` каталог:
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

У майбутньому ми плануємо краще підтримувати цей випадок, щоб уникнути необхідності в додатковій вкладеній директорії в `src/content/docs/`.
### Використання Starlight з SSR <a id="використання-starlight-з-ssr"></a>

Щоб увімкнути SSR, дотримуйтесь посібника [“Адаптери для рендерингу на вимогу”](https://docs.astro.build/en/guides/server-side-rendering/) в документації Astro, щоб додати серверний адаптер до вашого проєкту Starlight.
Сторінки документації, згенеровані Starlight, попередньо рендеряться за замовчуванням незалежно від режиму виводу вашого проєкту. Щоб вимкнути попередній рендеринг ваших сторінок Starlight, встановіть [параметр конфіґурації `prerender`](/uk/reference/configuration/#prerender) у значення `false`.