---
title: Значки | Starlight
source_url: https://starlight.astro.build/ru/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:38.510764Z'
content_hash: dfe45a87e4f2d89d685a2c6b5878d902de6dda416dbb9c2743973fd7fae9d129
breadcrumbs: []
parent: null
order: 470
license: null
---

# Значки <a id="_top"></a>

Для отображения небольших фрагментов информации, таких как статус или категория, используйте компонент `<Badge>`.
*Превью*
Новинка

## Импорт <a id="импорт"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте значки с помощью компонента `<Badge>`, с передачей желаемого содержимого через атрибут [`text`](#text).
По умолчанию значок будет использовать акцентный цвет темы вашего сайта.
Чтобы использовать встроенный цвет значка, установите для атрибута [`variant`](#variant) одно из поддерживаемых значений.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Примечание" variant="note" />- <Badge text="Успешно" variant="success" />- <Badge text="Совет" variant="tip" />- <Badge text="Внимание" variant="caution" />- <Badge text="Опасность" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Примечание" variant="note" /%}- {% badge text="Успешно" variant="success" /%}- {% badge text="Совет" variant="tip" /%}- {% badge text="Внимание" variant="caution" /%}- {% badge text="Опасность" variant="danger" /%}
```
*Превью*

- 
Примечание

- 
Успешно

- 
Совет

- 
Внимание

- 
Опасность


### Использование разных размеров <a id="использование-разных-размеров"></a>

Используйте атрибут [`size`](#size) для управления размером текста значка.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Новинки" size="small" />- <Badge text="Новинки и улучшения" size="medium" />- <Badge text="Новинки, улучшения и другое" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Новинки" size="small" /%}- {% badge text="Новинки и улучшения" size="medium" /%}- {% badge text="Новинки, улучшения и другое" size="large" /%}
```
*Превью*

- 
Новинки

- 
Новинки и улучшения

- 
Новинки, улучшения и другое


### Настройка значков <a id="настройка-значков"></a>

Настраивайте значки, используя другие атрибуты `<span>`, такие как `class` или `style`, с помощью пользовательского CSS.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="Свой текст" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="Свой текст" variant="success" style="font-style: italic;" /%}
```
*Превью*
Свой текст

## Параметры `<Badge>` <a id="параметры-badge"></a>

**Реализация:** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
Компонент `<Badge>` принимает следующие параметры, а также любые [другие атрибуты `<span>`](https://developer.mozilla.org/ru/docs/Web/HTML/Global_attributes):
### `text` <a id="text"></a>

**обязательный**  

**тип:** `string`
Текстовое содержимое для отображения в значке.
### `variant` <a id="variant"></a>

**тип:** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**по умолчанию:** `'default'`
Вариант цвета значка для использования: `note` (синий), `tip` (фиолетовый), `danger` (красный), `caution` (оранжевый), `success` (зелёный) или `default` (акцентный цвет темы).
### `size` <a id="size"></a>

**тип:** `'small' | 'medium' | 'large'`
Определяет размер отображаемого значка.