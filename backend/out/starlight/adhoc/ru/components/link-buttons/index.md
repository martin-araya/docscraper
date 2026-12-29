---
title: Кнопки-ссылки | Starlight
source_url: https://starlight.astro.build/ru/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:58.387709Z'
content_hash: 31dbef53ef40521a98e27a3a53a3a64104ea5f978c7c9f4ee591fd4a5f0c87db
breadcrumbs: []
parent: null
order: 476
license: null
---

# Кнопки-ссылки <a id="_top"></a>

Для отображения визуально различимых ссылок, призывающих к действию, используйте компонент `<LinkButton>`.
*Превью*
[Прочитайте документацию](/ru/getting-started/)

## Импорт <a id="импорт"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Используйте компонент `<LinkButton>` для визуального выделения ссылок, призывающих к действию.
Кнопка-ссылка полезна для направления пользователей к наиболее релевантному или действующему контенту и часто используется на целевых страницах.
`<LinkButton>` требует обязательного заполнения атрибута [`href`](#href).
Кроме того, можно настроить внешний вид кнопки ссылки с помощью атрибута [`variant`](#variant), который может иметь одно из следующих значений: `primary` (по умолчанию), `secondary` или `minimal`.
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/ru/getting-started/">Первые шаги</LinkButton><LinkButton href="/ru/reference/configuration/" variant="secondary">  Справочник по конфигурации</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/ru/getting-started/" %}Первые шаги{% /linkbutton %}
{% linkbutton href="/ru/reference/configuration/" variant="secondary" %}Справочник по конфигурации{% /linkbutton %}
```
*Превью*
[Первые шаги](/ru/getting-started/)
[Справочник по конфигурации](/ru/reference/configuration/)

### Добавление иконок <a id="добавление-иконок"></a>

Включите иконку в кнопку-ссылку, используя атрибут [`icon`](#icon), содержащий имя [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
Атрибут [`iconPlacement`](#iconplacement) можно использовать для размещения иконки перед текстом, задав ему значение `start` (по умолчанию `end`).
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build"  variant="secondary"  icon="external"  iconPlacement="start">  Похожие: Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build"   variant="secondary"   icon="external"   iconPlacement="start" %}Похожие: Astro{% /linkbutton %}
```
*Превью*
[Похожие: Astro](https://docs.astro.build)

## Параметры `<LinkButton>` <a id="параметры-linkbutton"></a>

**Реализация:** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
Компонент `<LinkButton>` принимает следующие параметры, а также любые [другие атрибуты `<a>`](https://developer.mozilla.org/ru/docs/Web/HTML/Element/a):
### `href` <a id="href"></a>

**обязательный**  

**тип:** `string`
URL-адрес, на который указывает кнопка-ссылка.
### `variant` <a id="variant"></a>

**тип:** `'primary' | 'secondary' | 'minimal'`  

**по умолчанию:** `'primary'`
Внешний вид кнопки-ссылки.
Установите значение `primary` для заметной ссылки с призывом к действию, использующей акцентный цвет темы, `secondary` — для менее заметной ссылки, или `minimal` — для ссылки с минимальным оформлением.
### `icon` <a id="icon"></a>

**тип:** `string`
Кнопка-ссылка может содержать атрибут `icon` с именем [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
### `iconPlacement` <a id="iconplacement"></a>

**тип:** `'start' | 'end'`  

**по умолчанию:** `'end'`
Определяет расположение значка по отношению к тексту кнопки-ссылки.