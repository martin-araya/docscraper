---
title: Вставки | Starlight
source_url: https://starlight.astro.build/ru/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:21.914963Z'
content_hash: 26fecba3724197f7e8482024608a71d3d191893880355c9603db7c0af55a829f
breadcrumbs: []
parent: null
order: 469
license: null
---

# Вставки <a id="_top"></a>

Для отображения второстепенной информации рядом с основным содержимым страницы используйте компонент `<Aside>`.
*Превью*

## Импорт <a id="импорт"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте вставки (также известные как «наставления» или «призывы») с помощью компонента `<Aside>`.
`<Aside>` может иметь дополнительный атрибут [`type`](#type), который управляет цветом, значком и заголовком по умолчанию.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>Некоторый контент.</Aside>
<Aside type="caution">Некоторое предостережение.</Aside>
<Aside type="tip">
Другой контент также поддерживается.
``` js// Например, фрагмент кода.```
</Aside>
<Aside type="danger">Никому не сообщайте свой пароль.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}Некоторый контент.{% /aside %}
{% aside type="caution" %}Некоторое предостережение.{% /aside %}
{% aside type="tip" %}Другой контент также поддерживается.
``` js// Например, фрагмент кода.```{% /aside %}
{% aside type="danger" %}Никому не сообщайте свой пароль.{% /aside %}
```
*Превью*

Starlight также предоставляет собственный синтаксис для рендеринга в Markdown и MDX в качестве альтернативы компоненту `<Aside>`.
Подробную информацию о пользовательском синтаксисе см. в руководстве [Создание контента в Markdown](/ru/guides/authoring-content/#%D0%B2%D1%81%D1%82%D0%B0%D0%B2%D0%BA%D0%B8).
### Использование пользовательских заголовков <a id="использование-пользовательских-заголовков"></a>

Переопределяйте стандартные заголовки вставок, используя атрибут [`title`](#title).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="Осторожно!">  Предупреждение *с* пользовательским заголовком.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="Осторожно!" %}Предупреждение *с* пользовательским заголовком.{% /aside %}
```
*Превью*

### Использование пользовательских иконок <a id="использование-пользовательских-иконок"></a>

Переопределяйте стандартные иконки боковой панели, используя атрибут [`icon`](#icon) с именем одной из [встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  Подсказка *с* пользовательской иконкой.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}Подсказка *с* пользовательской иконкой.{% /aside %}
```
*Превью*

## Параметры `<Aside>` <a id="параметры-aside"></a>

**Реализация:** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
Компонент `<Aside>` принимает следующие параметры:
### `type` <a id="type"></a>

**тип:** `'note' | 'tip' | 'caution' | 'danger'`  

**по умолчанию:** `'note'`
Тип вставки для отображения:
- `note` (по умолчанию), вставка синего цвета, с информационной иконкой.
- `tip`, вставка фиолетового цвета, с иконкой ракеты.
- `caution`, вставка жёлтого цвета, с треугольной предупреждающей иконкой.
- `danger`, вставка красного цвета, с восьмиугольнаой предупреждающей иконкой.

### `title` <a id="title"></a>

**тип:** `string`
Заголовок вставки для отображения.
Если `title` не установлен, будет использоваться заголовок по умолчанию для текущего `type` вставки.
### `icon` <a id="icon"></a>

**тип:** [`StarlightIcon`](/ru/reference/icons/#%D1%82%D0%B8%D0%BF-starlighticon)
Вставка может включать атрибут `icon`, содержащий имя одной из [встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).