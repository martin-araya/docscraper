---
title: Карточки-ссылки | Starlight
source_url: https://starlight.astro.build/ru/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:15.207054Z'
content_hash: e88c9ec513faf2f3a3007f783e3d1519e4d503af20816ea4a771dbbbe61706be
breadcrumbs: []
parent: null
order: 477
license: null
---

# Карточки-ссылки <a id="_top"></a>

Для создания карточек-ссылок на разные страницы используйте компонент `<LinkCard>`.
*Превью*
[Кастомизация Starlight](/ru/guides/customization/)Узнайте, как сделать ваш сайт на Starlight уникальным с помощью пользовательских стилей, шрифтов и многого другого.

## Импорт <a id="импорт"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте карточку-ссылку с помощью компонента `<LinkCard>`.
Каждый компонент `<LinkCard>` требует использования атрибутов [`title`](#title) и [`href`](#href).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Создание контента в Markdown"  href="/ru/guides/authoring-content/"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Создание контента в Markdown" href="/ru/guides/authoring-content/" /%}
```
*Превью*
[Создание контента в Markdown](/ru/guides/authoring-content/)

### Добавление описания ссылки <a id="добавление-описания-ссылки"></a>

Добавьте краткое описание к карточке-ссылке с помощью атрибута [`description`](#description).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Интернационализация"  href="/ru/guides/i18n/"  description="Настройте Starlight для поддержки нескольких языков."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Интернационализация"   href="/ru/guides/i18n/"   description="Настройте Starlight для поддержки нескольких языков." /%}
```
*Превью*
[Интернационализация](/ru/guides/i18n/)Настройте Starlight для поддержки нескольких языков.

### Группировка карточек-ссылок <a id="группировка-карточек-ссылок"></a>

Отображайте несколько карточек-ссылок рядом друг с другом при наличии свободного места, группируя их с помощью компонента [`<CardGrid>`](/ru/components/card-grids/).
См. пример в статье [Группировка карточек](/ru/components/card-grids/#%D0%B3%D1%80%D1%83%D0%BF%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%BA%D0%B0-%D0%BA%D0%B0%D1%80%D1%82%D0%BE%D1%87%D0%B5%D0%BA).
## Параметры `<LinkCard>` <a id="параметры-linkcard"></a>

**Реализация:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
Компонент `<LinkCard>` принимает следующие параметры, а также все остальные атрибуты элементов [`<a>`](https://developer.mozilla.org/ru/docs/Web/HTML/Element/a):
### `title` <a id="title"></a>

**обязательный**  

**тип:** `string`
Заголовок карточки-ссылки.
### `href` <a id="href"></a>

**обязательный**  

**тип:** `string`
URL-адрес, на который нужно ссылаться при взаимодействии с карточкой.
### `description` <a id="description"></a>

**тип:** `string`
Необязательное описание для отображения под заголовком.