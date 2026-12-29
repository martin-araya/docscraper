---
title: Вкладки | Starlight
source_url: https://starlight.astro.build/ru/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:38.821066Z'
content_hash: eb6449450a47eaea4e1162a7769588d899522cd0af87651a5f20ea2e0e8db479
breadcrumbs: []
parent: null
order: 479
license: null
---

# Вкладки <a id="_top"></a>

Для создания интерфейса с вкладками используйте компоненты `<Tabs>` и `<TabItem>`.
Вкладки полезны для группировки эквивалентной информации, когда пользователю нужно увидеть только один из нескольких вариантов.
*Превью*

<!-- tab: Звёзды -->
Сириус, Вега, Бетельгейзе
<!-- tab: Луны -->
Ио, Европа, Ганимед

## Импорт <a id="импорт"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Создавайте интерфейс с вкладками с помощью компонентов `<Tabs>` и `<TabItem>`.
Каждый компонент `<TabItem>` должен иметь атрибут [`label`](#label) для отображения пользователям.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Звёзды">Сириус, Вега, Бетельгейзе</TabItem>  <TabItem label="Луны">Ио, Европа, Ганимед</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Звёзды" %}Сириус, Вега, Бетельгейзе{% /tabitem %}
{% tabitem label="Луны" %}Ио, Европа, Ганимед{% /tabitem %}{% /tabs %}
```
*Превью*

<!-- tab: Звёзды -->
Сириус, Вега, Бетельгейзе
<!-- tab: Луны -->
Ио, Европа, Ганимед

### Синхронизация вкладок <a id="синхронизация-вкладок"></a>

Обеспечьте синхронизацию нескольких групп вкладок, добавив атрибут [`syncKey`](#synckey).
Все `<Tabs>` с одинаковым значением `syncKey` будут отображать одну и ту же активную метку.
Это позволит вашему читателю выбрать один раз (например, операционную систему или менеджер пакетов), и видеть, что их выбор сохраняется при переходе по страницам.
Чтобы синхронизировать связанные вкладки, добавьте идентичное свойство `syncKey` к каждому компоненту `<Tabs>` и убедитесь, что все они используют одни и те же метки `<TabItem>`:
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_Некоторые звёзды:_
<Tabs syncKey="constellations">  <TabItem label="Орион">Беллатрикс, Ригель, Бетельгейзе</TabItem>  <TabItem label="Близнецы">Поллукс, Кастор А, Кастор Б</TabItem></Tabs>
_Некоторые экзопланеты:_
<Tabs syncKey="constellations">  <TabItem label="Орион">HD 34445 b, Gliese 179 b, Wasp-82 b</TabItem>  <TabItem label="Близнецы">Поллукс b, HAT-P-24b, HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_Некоторые звёзды:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}Беллатрикс, Ригель, Бетельгейзе{% /tabitem %}
{% tabitem label="Gemini" %}Pollux, Castor A, Castor B{% /tabitem %}{% /tabs %}
_Некоторые экзопланеты:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}HD 34445 b, Gliese 179 b, Wasp-82 b{% /tabitem %}
{% tabitem label="Gemini" %}Pollux b, HAT-P-24b, HD 50554 b{% /tabitem %}{% /tabs %}
```
*Превью*

*Некоторые звёзды:*
<!-- tab: Орион -->
Беллатрикс, Ригель, Бетельгейзе
<!-- tab: Близнецы -->
Поллукс, Кастор А, Кастор Б

*Некоторые экзопланеты:*
<!-- tab: Орион -->
HD 34445 b, Gliese 179 b, Wasp-82 b
<!-- tab: Близнецы -->
Поллукс b, HAT-P-24b, HD 50554 b

### Добавление иконок <a id="добавление-иконок"></a>

Включите иконку в элемент вкладки, используя атрибут [`icon`](#icon), содержащий имя [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8), чтобы отобразить иконку рядом с меткой.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Звёзды" icon="star">    Сириус, Вега, Бетельгейзе  </TabItem>  <TabItem label="Луны" icon="moon">    Ио, Европа, Ганимед  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Звёзды" icon="star" %}Сириус, Вега, Бетельгейзе{% /tabitem %}
{% tabitem label="Луны" icon="moon" %}Ио, Европа, Ганимед{% /tabitem %}{% /tabs %}
```
*Превью*

<!-- tab: Звёзды -->

Сириус, Вега, Бетельгейзе
<!-- tab: Луны -->

Ио, Европа, Ганимед
## Параметры `<Tabs>` <a id="параметры-tabs"></a>

**Реализация:** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
Компонент `<Tabs>` объединяет несколько компонентов `<TabItem>` и принимает следующие параметры:
### `syncKey` <a id="synckey"></a>

**тип:** `string`
Ключ, используемый для синхронизации нескольких групп вкладок на нескольких страницах.
## Параметры `<TabItem>` <a id="параметры-tabitem"></a>

**Реализация:** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
Набор вкладок состоит из элементов вкладок, каждый из которых имеет следующие параметры:
### `label` <a id="label"></a>

**обязательный**  

**тип:** `string`
Элемент вкладки должен содержать атрибут `label`, содержащий текст, который будет отображаться на вкладке.
### `icon` <a id="icon"></a>

**тип:** `string`
Каждый элемент вкладки может включать атрибут `icon` с именем [одной из встроенных иконок Starlight](/ru/reference/icons/#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8), для отображения иконки рядом с меткой.