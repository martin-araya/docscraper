---
title: Карточные сетки | Starlight
source_url: https://starlight.astro.build/ru/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:36.676056Z'
content_hash: 5319d6e95e26fca48eb03ea336df1bf1aefb4e405dd5300ef2c8bb77da4fd154
breadcrumbs: []
parent: null
order: 471
license: null
---

# Карточные сетки <a id="_top"></a>

Чтобы обернуть несколько компонентов [`<Card>`](/ru/components/cards/) или [`<LinkCard>`](/ru/components/link-cards/) в сетку, используйте компонент `<CardGrid>`.
*Превью*

Звёзды
Сириус, Вега, Бетельгейзе
Луны
Ио, Европа, Ганимед
## Импорт <a id="импорт"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

### Группировка карточек <a id="группировка-карточек"></a>

Отображайте несколько компонентов [`<Card>`](/ru/components/cards/) рядом друг с другом при наличии свободного места, группируя их с помощью компонента `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="Зацените это" icon="open-book">    Интересный контент, который вы хотите выделить.  </Card>  <Card title="Другая фича" icon="information">    Дополнительная информация, которой вы хотите поделиться.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="Зацените это" icon="open-book" %}Интересный контент, который вы хотите выделить.{% /card %}
{% card title="Другая фича" icon="information" %}Дополнительная информация, которой вы хотите поделиться.{% /card %}{% /cardgrid %}
```
*Превью*

Зацените это
Интересный контент, который вы хотите выделить.
Другая фича
Дополнительная информация, которой вы хотите поделиться.
### Группировка карточек-ссылок <a id="группировка-карточек-ссылок"></a>

Отображайте несколько компонентов [`<LinkCard>`](/ru/components/link-cards/) рядом друг с другом при наличии свободного места, группируя их с помощью компонента `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard    title="Создание контента в Markdown"    href="/ru/guides/authoring-content/"  />  <LinkCard title="Компоненты" href="/ru/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Создание контента в Markdown" href="/ru/guides/authoring-content/" /%}
{% linkcard title="Компоненты" href="/ru/components/using-components/" /%}{% /cardgrid %}
```
*Превью*
[Создание контента в Markdown](/ru/guides/authoring-content/)
[Компоненты](/ru/components/using-components/)

### Смещение карточек <a id="смещение-карточек"></a>

Сместите второй столбец сетки по вертикали, чтобы добавить визуальный интерес, добавив атрибут [`stagger`](#stagger) к компоненту `<CardGrid>`.
Этот атрибут полезен на главной странице для отображения ключевых особенностей вашего проекта.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="Зацените это" icon="open-book">    Интересный контент, который вы хотите выделить.  </Card>  <Card title="Другая фича" icon="information">    Дополнительная информация, которой вы хотите поделиться.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="Зацените это" icon="open-book" %}Интересный контент, который вы хотите выделить.{% /card %}
{% card title="Другая фича" icon="information" %}Дополнительная информация, которой вы хотите поделиться.{% /card %}{% /cardgrid %}
```
*Превью*

Зацените это
Интересный контент, который вы хотите выделить.
Другая фича
Дополнительная информация, которой вы хотите поделиться.
## Параметры `<CardGrid>` <a id="параметры-cardgrid"></a>

**Реализация:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
Компонент `<CardGrid>` принимает следующие параметры:
### `stagger` <a id="stagger"></a>

**тип:** `boolean`
Определяет, нужно ли перемешивать карты в сетке или нет.