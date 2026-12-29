---
title: Карточки | Starlight
source_url: https://starlight.astro.build/ru/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:56.224629Z'
content_hash: 647c92a96d92210840148cc764f91fd9112ff4b2465961ea5b68f99ceb76243d
breadcrumbs: []
parent: null
order: 472
license: null
---

# Карточки <a id="_top"></a>

Для отображения контента в блоке со стилями Starlight используя компонент `<Card>`.
*Превью*

Луны
Ио, Европа, Ганимед
## Импорт <a id="импорт"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте карточки с помощью компонента `<Card>`, используя атрибут [`title`](#title) для добавления заголовка.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Зацените это">Интересный контент, который хочется выделить.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Зацените это" %}Интересный контент, который хочется выделить.{% /card %}
```
*Превью*

Зацените это
Интересный контент, который хочется выделить.
### Добавление иконок <a id="добавление-иконок"></a>

Включите иконку в карточку, используя атрибут [`icon`](#icon), содержащий имя [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Звёзды" icon="star">  Сириус, Вега, Бетельгейзе</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Звёзды" icon="star" %}Сириус, Вега, Бетельгейзе{% /card %}
```
*Превью*

Звёзды
Сириус, Вега, Бетельгейзе
### Группировка карточек <a id="группировка-карточек"></a>

Отображайте несколько карточек рядом друг с другом при наличии свободного места, группируя их с помощью компонента [`<CardGrid>`](/ru/components/card-grids/).
Пример смотрите в статье [Группировка карточек](/ru/components/card-grids/#%D0%B3%D1%80%D1%83%D0%BF%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%BA%D0%B0-%D0%BA%D0%B0%D1%80%D1%82%D0%BE%D1%87%D0%B5%D0%BA).
## Параметры `<Card>` <a id="параметры-card"></a>

**Реализация:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
Компонент `<Card>` принимает следующие параметры:
### `title` <a id="title"></a>

**обязательный**  

**тип:** `string`
Заголовок карточки для отображения.
### `icon` <a id="icon"></a>

**тип:** `string`
Карточка может содержать атрибут `icon`, содержащий имя [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).