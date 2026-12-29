---
title: Иконки | Starlight
source_url: https://starlight.astro.build/ru/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:19.008147Z'
content_hash: a3fdba8b28ab69714a4eb893f30856405ef005245b571f4deac3377f13aca3a4
breadcrumbs: []
parent: null
order: 475
license: null
---

# Иконки <a id="_top"></a>

Для отображения иконок из [встроенного набора Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8) используйте компонент `<Icon>`.
*Превью*

## Импорт <a id="импорт"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте иконки с помощью компонента `<Icon>`.
Иконка требует указания атрибута [`name`](#name) с именем [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8) и по желанию может включать атрибут [`label`](#label), чтобы обеспечить контекст для программ чтения с экрана.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="Логотип Starlight" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="Логотип Starlight" /%}
```
*Превью*

### Настройка иконок <a id="настройка-иконок"></a>

Атрибуты [`size`](#size) и [`color`](#color) можно использовать для настройки внешнего вида иконки с помощью единиц CSS и значений цвета.
Атрибут [`class`](#class) можно использовать для добавления пользовательских классов CSS к иконке.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*Превью*

## Параметры `<Icon>` <a id="параметры-icon"></a>

**Реализация:** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
Компонент `<Icon>` принимает следующие параметры:
### `name` <a id="name"></a>

**обязательный**  

**тип:** [`StarlightIcon`](/ru/reference/icons/#%D1%82%D0%B8%D0%BF-starlighticon)
Имя отображаемой иконки, из набора [встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
### `label` <a id="label"></a>

**тип:** `string`
Необязательная метка, обеспечивающая контекст для вспомогательных технологий, таких как программы чтения с экрана.
Если `label` не задана, иконка будет полностью скрыта от вспомогательных технологий.
В этом случае убедитесь, что контекст понятен и без иконки.
Например, ссылка, содержащая только иконку, **обязательно** должна содержать атрибут `label`, чтобы быть доступной, но если ссылка содержит текст, а иконка является чисто декоративной, опустить `label` может быть вполне разумно.
### `size` <a id="size"></a>

**тип:** `string`
Размер иконки, заданный с помощью единиц CSS. Например, `2rem`.
### `color` <a id="color"></a>

**тип:** `string`
Цвет иконки с использованием значения цвета CSS. Например, `red`.
### `class` <a id="class"></a>

**тип:** `string`
Пользовательские классы CSS для добавления к иконке.