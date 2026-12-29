---
title: Страницы | Starlight
source_url: https://starlight.astro.build/ru/guides/pages
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:34.114581Z'
content_hash: 1daa99833c4fa89029b3358eb8cb59009c025887f7203b9c6e345c37435ea4b2
breadcrumbs: []
parent: null
order: 488
license: null
---

# Страницы <a id="_top"></a>

Starlight генерирует HTML-страницы вашего сайта на основе вашего контента с гибкими опциями, предоставляемыми через интерфейс Markdown.
Кроме того, проекты Starlight имеют полный доступ к [мощным инструментам создания страниц Astro](https://docs.astro.build/ru/basics/astro-pages/).
В этом руководстве объясняется, как работает генерация страниц в Starlight.
## Содержимое страниц <a id="содержимое-страниц"></a>

### Форматы файлов <a id="форматы-файлов"></a>

Starlight поддерживает создание контента в Markdown и MDX без необходимости настройки.
Вы можете добавить поддержку Markdoc, следуя [руководству](/ru/guides/authoring-content/#markdoc).
### Добавление страниц <a id="добавление-страниц"></a>

Добавляйте новые страницы на свой сайт, создавая файлы `.md` или `.mdx` в `src/content/docs/`.
Используйте подпапки для организации файлов и создания нескольких сегментов пути.
Например, следующая файловая структура будет генерировать страницы `example.com/hello-world` и `example.com/reference/faq`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
      - 

> **reference/**

        - faq.md

### Типобезопасные метаданные <a id="типобезопасные-метаданные"></a>

Все страницы Starlight используют настраиваемый [общий набор свойств метаданных](/ru/reference/frontmatter/) для контроля отображения страницы:
```md
---title: Привет, мир!description: Это страница на моем сайте, работающем на Starlight---
```

Если вы что-то забудете, Starlight сообщит вам об этом.
## Пользовательские страницы <a id="пользовательские-страницы"></a>

Для расширенных вариантов использования вы можете добавлять собственные страницы, создав каталог `src/pages/`.
Каталог `src/pages/` использует [маршрутизацию на основе файлов Astro](https://docs.astro.build/ru/basics/astro-pages/#%D0%BC%D0%B0%D1%80%D1%88%D1%80%D1%83%D1%82%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F-%D0%BD%D0%B0-%D0%BE%D1%81%D0%BD%D0%BE%D0%B2%D0%B5-%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2) и включает поддержку файлов с расширением `.astro` помимо других форматов страниц.
Это полезно, если вам нужно создать страницу с полностью настраиваемым макетом или создать страницу из альтернативного источника данных.
Например, в этом проекте содержимое Markdown смешивается в `src/content/docs/` с маршрутами Astro и HTML в `src/pages/`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
  - 

> **pages/**

    - custom.astro
    - archived.html

Подробнее читайте в [руководстве «Страницы» в документации Astro](https://docs.astro.build/ru/basics/astro-pages/).
### Использование дизайна Starlight на пользовательских страницах <a id="использование-дизайна-starlight-на-пользовательских-страницах"></a>

Чтобы использовать макет Starlight на пользовательских страницах, оберните содержимое страницы [компонентом `<StarlightPage>`](#%D0%BA%D0%BE%D0%BC%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%82-starlightpage).
Это может быть полезно, если вы динамически генерируете контент, но всё же хотите использовать дизайн Starlight.
Чтобы добавить ссылки-якоря к заголовкам, соответствующие стилю ссылок-якорей Markdown в Starlight, вы можете использовать компонент [`<AnchorHeading>`](#%D0%BA%D0%BE%D0%BC%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%82-anchorheading) на своих пользовательских страницах.
*src/pages/custom-page/example.astro*

```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';import CustomComponent from './CustomComponent.astro';---
<StarlightPage frontmatter={{ title: 'Моя персонализированная страница' }}>  <p>Это пользовательская страница с пользовательским компонентом:</p>  <CustomComponent />
  <AnchorHeading level="2" id="learn-more">Узнать больше</AnchorHeading>  <p>    <a href="https://starlight.astro.build/">      Узнайте больше в документации Starlight    </a>  </p></StarlightPage>
```

#### Компонент `<StarlightPage>` <a id="компонент-starlightpage"></a>

Компонент `<StarlightPage />` отображает полную страницу контента с использованием макета и стилей Starlight.
```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';---
<StarlightPage frontmatter={{ title: 'Моя пользовательская страница' }}>  <!-- Содержимое пользовательской страницы --></StarlightPage>
```

Компонент `<StarlightPage />` принимает следующие параметры.
##### `frontmatter` <a id="frontmatter"></a>

**обязательный**  

**тип:** `StarlightPageFrontmatter`
Установка [метаданных](/ru/reference/frontmatter/) для этой страницы, аналогично метаданным на страницах Markdown.
Свойство [`title`](/ru/reference/frontmatter/#title-%D0%BE%D0%B1%D1%8F%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE) является обязательным, а все остальные свойства — нет.
Следующие свойства отличаются от метаданных Markdown:
- Свойство [`slug`](/ru/reference/frontmatter/#slug) не поддерживается и устанавливается автоматически на основе URL-адреса пользовательской страницы.
- Свойство  требует указания URL-адреса для отображения ссылки на редактирование.
- Свойство [`sidebar`](/ru/reference/frontmatter/#sidebar) для настройки отображения страницы в [автогенерируемых группах ссылок](/ru/reference/configuration/#sidebar) недоступно. Страницы, использующие компонент `<StarlightPage />`, не являются частью коллекции и не могут быть добавлены в автоматически созданную группу боковой панели.
- Свойство [`draft`](/ru/reference/frontmatter/#draft) лишь отображает [уведомление](/ru/reference/overrides/#draftcontentnotice) о том, что страница является черновиком, но не исключает её автоматически из продакшен-сборок.

##### `sidebar` <a id="sidebar"></a>

**тип:** [`SidebarItem[]`](/ru/reference/configuration/#sidebaritem)  

**по умолчанию:** боковая панель, созданная на основе [глобальной конфигурации `sidebar`](/ru/reference/configuration/#sidebar)
Предоставление настраиваемой боковой панели навигации для этой страницы.
Если этот параметр не установлен, на странице будет использоваться глобальная боковая панель по умолчанию.
Например, следующая страница переопределяет стандартную боковую панель со ссылкой на главную страницу и группой ссылок на другие пользовательские страницы.
```text
<StarlightPage  frontmatter={{ title: 'Орион' }}  sidebar={[    { label: 'Главная', link: '/' },    {      label: 'Созвездия',      items: [        { label: 'Андромеда', link: '/andromeda/' },        { label: 'Орион', link: '/orion/' },        { label: 'Малая Медведица', link: '/ursa-minor/', badge: 'Заглушка' },      ],    },  ]}  >Пример контента.</StarlightPage>
```

Подробнее о доступных вариантах настройки боковой панели см. в руководстве [Боковая панель](/ru/guides/sidebar/).
##### `hasSidebar` <a id="hassidebar"></a>

**тип:** `boolean`  

**по умолчанию:** `false` если [`frontmatter.template`](/ru/reference/frontmatter/#template) имеет значение `'splash'`, в противном случае `true`
Отображение боковой панели на этой странице.
##### `headings` <a id="headings"></a>

**тип:** `{ depth: number; slug: string; text: string }[]`  

**по умолчанию:** `[]`
Предоставление массива всех заголовков на этой странице.
Starlight сгенерирует оглавление страницы из этих заголовков, если они предусмотрены.
##### `dir` <a id="dir"></a>

**тип:** `'ltr' | 'rtl'`  

**по умолчанию:** направление письма для текущей локали
Установка направления письма для содержимого этой страницы.
##### `lang` <a id="lang"></a>

**тип:** `string`  

**по умолчанию:** язык текущей локали
Установка языкового тега BCP-47 для содержимого этой страницы, например: `en`, `zh-CN` или `pt-BR`.
##### `isFallback` <a id="isfallback"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Отображение [резервного контента](/ru/guides/i18n/#%D1%80%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D1%8B%D0%B9-%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%BD%D1%82), если перевод на текущий язык отсутствует.
#### Компонент `<AnchorHeading>` <a id="компонент-anchorheading"></a>

Компонент `<AnchorHeading />` отображает HTML-элемент заголовка с кликабельной ссылкой-якорем, соответствующей стилям Markdown в Starlight.
```text
---import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';---
<AnchorHeading level="2" id="sub-heading">Подзаголовок</AnchorHeading>
```

Он принимает следующие свойства, а также любые другие допустимые [глобальные HTML-атрибуты](https://developer.mozilla.org/ru/docs/Web/HTML/Reference/Global_attributes).
##### `level` <a id="level"></a>

**обязательный**  

**тип:** `1 | 2 | 3 | 4 | 5 | 6`
Уровень заголовка для отображения.
Например, `level="1"` отобразит элемент `<h1>`.
##### `id` <a id="id"></a>

**обязательный**  

**тип:** `string`
Уникальный идентификатор для этого заголовка.
Он будет использован в качестве атрибута `id` отображаемого заголовка, и значок якоря будет ссылаться на него.