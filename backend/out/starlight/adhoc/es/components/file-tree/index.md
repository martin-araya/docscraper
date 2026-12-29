---
title: Árbol de archivos | Starlight
source_url: https://starlight.astro.build/es/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:35.994768Z'
content_hash: 6cc3caa297e59cd3d3be61c40e0090390ae075fb67a6152ba4c5734605e8f4ed
breadcrumbs: []
parent: null
order: 92
license: null
---

# Árbol de archivos <a id="_top"></a>

Para mostrar la estructura de un directorio con iconos de archivo y subdirectorios colapsables, usa el componente `<FileTree>`.
*Preview*

- astro.config.mjs un archivo **importante**
- package.json
- README.md
- 

> **src**

  - 

> **components**

    - **Header.astro**
  - …
- 

> **pages/**

  - …

## Importación <a id="importación"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Muestra un árbol de archivos con iconos de archivo y subdirectorios colapsables usando el componente `<FileTree>`.
Especifica la estructura de tus archivos y directorios con una [lista Markdown no ordenada](https://www.markdownguide.org/basic-syntax/#unordered-lists) dentro de `<FileTree>`.
Crea un subdirectorio usando una lista anidada o agrega una `/` al final de un elemento de la lista para renderizarlo como un directorio sin contenido específico.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/{% /filetree %}
```
*Preview*

- astro.config.mjs
- package.json
- 

> **src**

  - 

> **components**

    - Header.astro
    - Title.astro
  - 

> **pages/**

    - …

### Resaltar entradas <a id="resaltar-entradas"></a>

Haz que un archivo o directorio destaque haciendo que su nombre esté en negrita, por ejemplo, `**README.md**`.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - **Header.astro**    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - **Header.astro**    - Title.astro{% /filetree %}
```
*Preview*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### Agregar comentarios <a id="agregar-comentarios"></a>

Agrega un comentario a un archivo o directorio agregando más texto después del nombre.
El formateo de Markdown en línea como negritas e itálicas es compatible en los comentarios.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro un archivo **importante**    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro un archivo **importante**    - Title.astro{% /filetree %}
```
*Preview*

- 

> **src**

  - 

> **components**

    - Header.astro un archivo **importante**
    - Title.astro

### Agregar marcadores de posición <a id="agregar-marcadores-de-posición"></a>

Agrega archivos y directorios de marcador de posición usando `...` o `…` como nombre.
Esto puede ser útil para indicar a un lector que se espera que una carpeta contenga más elementos sin especificarlos todos explícitamente.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro    - …
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro    - …{% /filetree %}
```
*Preview*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### Escapar de los caracteres especiales <a id="escapar-de-los-caracteres-especiales"></a>

Escapa de caracteres especiales, como los guiones bajos o los espacios, en los nombres de archivo rodeándolos con comillas invertidas.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- `__init__.py`- `Hola mundo.txt`- **`LÉEME PRIMERO.md`**
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- `__init__.py`- `Hola mundo.txt`- **`LÉEME PRIMERO.md`**{% /filetree %}
```
*Preview*

- `__init__.py`
- `Hello mundo.txt`
- **`LÉEME PRIMERO.md`**

## Props de `<FileTree>` <a id="props-de-filetree"></a>

**Implementación:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
El componente `<FileTree>` no acepta ninguna propiedad.