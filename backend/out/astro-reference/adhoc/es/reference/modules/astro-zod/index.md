---
title: Referencia de la API de Zod | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-zod
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:54.822121Z'
content_hash: 5f2fd84103a8b40fd8836e880873ee630205635402bac667b744b2ef7b5ff969
breadcrumbs: []
parent: null
order: 188
license: null
source_type: file
extracted_at: '2026-11-30T21:39:54.822121+00:00'
---

# Referencia de la API de Zod <a id="_top"></a>

[Zod](https://github.com/colinhacks/zod) es una librería de declaración y validación de esquemas basada en TypeScript. Te permite definir esquemas que puedes usar para validar y transformar datos, desde tipos sencillos (p. ej., `string`, `number`) hasta estructuras de datos complejas (p. ej, objetos anidados).
El módulo `astro/zod` expone una reexportación de Zod que te permite acceder a todas las funciones de Zod v4. Al usar este módulo, no es necesario que instales Zod por tu cuenta. Esto también garantiza que tu proyecto use las mismas versiones de la API que usa Astro al usar funciones como [Colecciones de contenido (EN)](/es/guides/content-collections/) o [Acciones](/es/guides/actions/).
Consulta la [página web de Zod](https://zod.dev/) para obtener documentación completa sobre cómo funciona Zod y qué funciones están disponibles.
## Importa desde `astro/zod` <a id="importa-desde-astrozod"></a>
[Sección titulada «Importa desde astro/zod»](#importa-desde-astrozod)

```ts
import { z } from 'astro/zod';
```

### `z` <a id="z"></a>
[Sección titulada «z»](#z)

**Tipo:** `object`
La utilidad `z` te permite acceder a validadores para una amplia variedad de tipos de datos, métodos y tipos para trabajar con tus datos.
Aprende más sobre la utilidad `z` en la [documentación de Zod](https://zod.dev/basics)
#### Validadores comunes de tipos de datos <a id="validadores-comunes-de-tipos-de-datos"></a>
[Sección titulada «Validadores comunes de tipos de datos»](#validadores-comunes-de-tipos-de-datos)

Con Zod, puedes validar cualquier tipo de dato, como [tipos primitivos](https://zod.dev/api#primitives), [objetos](https://zod.dev/api#objects), [listas](https://zod.dev/api#arrays) y mucho más.
El siguiente ejemplo muestra una hoja de referencia con muchos tipos de datos habituales de Zod para crear un esquema `user`:
```ts
import { z } from 'astro/zod';
const user = z.object({  username: z.string(),  name: z.string().min(2),  email: z.email(),  role: z.enum(['admin', 'editor']),  language: z.enum(['en', 'fr', 'es']).default('en'),  hobbies: z.array(z.string()),  age: z.number(),  isEmailConfirmed: z.boolean(),  inscriptionDate: z.date(),  website: z.url().optional(),});
```

#### Extrayendo un tipo de TypeScript <a id="extrayendo-un-tipo-de-typescript"></a>
[Sección titulada «Extrayendo un tipo de TypeScript»](#extrayendo-un-tipo-de-typescript)

Zod te permite crear un tipo de TypeScript a partir de cualquier esquema [usando la inferencia de tipos de Zod](https://zod.dev/basics#inferring-types). Esto puede resultar útil para describir la estructura de datos esperada al [definir las propiedades de los componentes](/es/guides/typescript/#propiedades-de-componente).
El siguiente ejemplo crea un tipo `User` basado en el esquema anterior:
```ts
type User = z.infer<typeof user>;
/* El tipo `User` será: * type User = { *   username: string; *   name: string; *   email: string; *   role: 'admin' | 'editor'; *   language: 'en' | 'fr' | 'es'; *   hobbies: string[]; *   age: number; *   isEmailConfirmed: boolean; *   inscriptionDate: Date; *   website?: string | undefined; * } */
```

#### Uso de los métodos de Zod <a id="uso-de-los-métodos-de-zod"></a>
[Sección titulada «Uso de los métodos de Zod»](#uso-de-los-métodos-de-zod)

Zod ofrece diversos métodos de esquema para [personalizar los mensajes de error](https://zod.dev/error-customization), [transformar datos](https://zod.dev/api#transforms) o crear [lógicas de validación personalizadas](https://zod.dev/api#refinements).
```ts
import { z } from 'astro/zod';
// Personalizar el mensaje de errorconst nonEmptyStrings = z.array(z.string()).nonempty('¡No puede estar vacío!');
// Validar un dato de un esquemanonEmptyStrings.parse([]); // lanzará nuestro error personalizado
// Crear un objeto a partir de una URL para una imagen decorativaconst decorativeImg = z.string().transform((value) => {  return { src: value, alt: '' };});
// Crear un validador personalizado y un mensaje de error para una cadena de textoconst constrainedString = z  .string()  .refine((val) => val.length > 0 && val.length <= 255, {    error: 'Debe tener entre 1 y 255 caracteres.',  });
```

### Importaciones individuales <a id="importaciones-individuales"></a>
[Sección titulada «Importaciones individuales»](#importaciones-individuales)

Alternativamente, puedes importar todos los validadores, métodos y tipos de Zod disponibles en la [utilidad `z`](#z) directamente desde el módulo.
En el siguiente ejemplo se importa `coerce` para crear un objeto `Date` a partir de una cadena de fecha:
```ts
import { coerce } from 'astro/zod';
const publishedOn = coerce.date();const publicationDate = publishedOn.parse('2025-12-03');
```
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)