---
title: Экологичная документация | Starlight
source_url: https://starlight.astro.build/ru/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:21.591249Z'
content_hash: 81af6ef25322aa390781c03faa439ee39f00afd6ff0b016883afd391062a840d
breadcrumbs: []
parent: null
order: 481
license: null
---

# Экологичная документация <a id="_top"></a>

Оценки влияния интернет-индустрии на климат варьируются от [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) до [4% глобальных выбросов углерода](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), что близко к выбросам авиационной индустрии.
Расчет экологического воздействия веб-сайта включает в себя множество сложных факторов, но в данном руководстве перечислены несколько советов по снижению экологического следа вашего сайта с документацией.
Хорошая новость в том, что выбор Starlight — отличное начало.
Согласно Website Carbon Calculator, этот сайт [чище, чем 98% протестированных веб-страниц](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), производя 0,01 г CO₂ за каждое посещение страницы.
## Вес страницы <a id="вес-страницы"></a>

Чем больше данных передает веб-страница, тем больше энергетических ресурсов она требует.
В апреле 2023 года, медианная веб-страница требовала от пользователя скачать более 2 000 КБ данных, согласно [данным из HTTP Archive](https://httparchive.org/reports/state-of-the-web).
Starlight создает страницы лёгкими, настолько, насколько это возможно.
Например, при первом посещении пользователь загрузит менее 50 КБ сжатых данных, что составляет всего 2,5% от медианного значения HTTP архива.
При хорошей стратегии кэширования последующие навигации могут загружать всего 10 КБ.
### Изображения <a id="изображения"></a>

Хоть Starlight и предлагает лёгкие страницы по умолчанию, изображения, которые вы добавляете на страницы документации, могут быстро увеличивать вес вашей страницы.
Starlight использует [оптимизировацию ресурсов](https://docs.astro.build/ru/guides/images/) Astro для оптимизации локальных изображений в ваших файлах Markdown и MDX.
### UI-компоненты <a id="ui-компоненты"></a>

Компоненты, на UI-фреймворках, как React или Vue, могут легко добавлять большие объемы JavaScript на страницу.
Поскольку Starlight основан на Astro, эти компоненты по умолчанию **не загружают клиентский JavaScript** благодаря [островкам Astro](https://docs.astro.build/ru/concepts/islands/).
### Кэширование <a id="кэширование"></a>

Кэширование управляет тем, как долго браузер хранит и повторно использует данные, которые он уже загрузил.
Хорошая стратегия кэширования гарантирует, что пользователь получает новое содержание как можно быстрее, когда оно меняется, но также избегает бесполезной повторной загрузки одного и того же содержания снова и снова, когда оно не изменилось.
Самым распространённым способом настройки кэширования является использование [HTTP-заголовка `Cache-Control`](https://csswizardry.com/2019/03/cache-control-for-civilians/).
При использовании Starlight вы можете установить длительное время кэширования для всего, что находится в каталоге `/_astro/`.
Этот каталог содержит CSS, JavaScript и другие ресурсы, которые можно безопасно кэшировать навсегда, что позволяет снизить избыточные загрузки:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Как настроить кэширование зависит от вашего веб-хоста. Например, Vercel автоматически применяет эту стратегию кэширования без необходимости настройки, в то же время вы можете установить [заголовки для Netlify](https://docs.netlify.com/routing/headers/), добавив файл `public/_headers` в ваш проект:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Потребление энергии <a id="потребление-энергии"></a>

То, как реализована веб-страница может влиять на потребление энергии при её запуске на устройстве пользователя.
За счет минимального использования JavaScript, Starlight снижает объем вычислительных ресурсов, необходимых телефону, планшету или компьютеру пользователя для загрузки и отображения страниц.
Будьте внимательны при добавлении функций, таких как скрипты отслеживания аналитики или контент, зависящий от JavaScript, например, встроенные видео, так как они могут увеличить энергопотребление страницы.
Если вам необходима аналитика, рассмотрите выбор легковесного варианта, такого как [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) или [Plausible](https://plausible.io/).
Встроенные видео, такие как YouTube и Vimeo, можно улучшить, ожидая [взаимодействие пользователя для загрузки видео](https://web.dev/iframe-lazy-loading/).
Пакеты, такие как [`astro-embed`](https://www.npmjs.com/package/astro-embed), могут помочь с часто используемыми сервисами.
## Хостинг <a id="хостинг"></a>

Место, где размещена веб-страница, может иметь большое влияние на то, насколько экологичен ваш сайт с документацией.
Дата-центры и серверные фермы могут оказывать значительное экологическое воздействие, включая высокий энергопотребление и интенсивное использование воды.
Выбор хостинга, использующего возобновляемую энергию, снизит выбросы углерода для вашего сайта. [Справочник Green Web](https://www.thegreenwebfoundation.org/directory/) — один из инструментов, который может помочь вам найти хостинговые компании, работающие с экологически чистой энергией.
## Сравнения <a id="сравнения"></a>

Хотите сравнивить другие фреймворки для документации?
Эти тесты с использованием [Website Carbon Calculator](https://www.websitecarbon.com/) сравнивают аналогичные страницы, созданные с помощью разных инструментов.
```mermaid
block-beta
columns 3
  h_0["<b>Фреймворк</b>"]
  h_1["<b>CO₂ на каждое посещение страницы</b>"]
  h_2["<b>Рейтинг</b>"]
  c_0_0["Starlight"]
  c_0_1["0,01 г"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0,04 г"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0,04 г"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0,04 г"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0,04 г"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0,05 г"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0,05 г"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0,08 г"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0,09 г"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0,09 г"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0,10 г"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0,11 г"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0,44 г"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0,73 г"]
  c_13_2["F"]
```

| Фреймворк | CO₂ на каждое посещение страницы | Рейтинг |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0,01 г | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0,04 г | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0,04 г | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0,04 г | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0,04 г | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0,05 г | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0,05 г | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0,08 г | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0,09 г | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0,09 г | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0,10 г | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0,11 г | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0,44 г | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0,73 г | F |


Данные собраны 21 апреля 2026 г.. Нажмите на ссылку, чтобы увидеть актуальные данные.
## Дополнительные ресурсы <a id="дополнительные-ресурсы"></a>

### Инструменты <a id="инструменты"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Статьи и выступления <a id="статьи-и-выступления"></a>

- [Построение более экологичного веба](https://youtu.be/EfPoOt7T5lg), выступление Мишель Баркер
- [Стратегии устойчивого веб-развития в организации](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), статья Мишель Баркер
- [Экологически устойчивый веб для каждого](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), выступление Тома Гринвуда
- [Как веб-контент может влиять на энергопотребление](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), статья Бенджамина Пулена и Саймона Фрейзера.