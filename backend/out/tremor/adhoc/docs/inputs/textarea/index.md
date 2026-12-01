---
title: Textarea - Tremor
source_url: https://www.tremor.so/docs/inputs/textarea
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:20.864115Z'
content_hash: 9f4f77e6bf3ef026de6f74253aa91f6df4dbef951f359148436ee9055f612093
breadcrumbs: []
parent: null
order: 19
license: null
source_type: file
extracted_at: '2026-11-30T21:39:20.864115+00:00'
---

Inputs
# Textarea

One or more line texual input.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Textarea)
Preview
Code
```tsx
import { Textarea } from '@/components/Textarea';  export const TextareaHero = () => (  <div className="flex justify-center">    <Textarea placeholder="Write something..." />  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-component)Add component: <a id="add-component"></a>
1. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Textarea [v1.0.0]
import React from "react"
import { cx, focusInput, hasErrorInput } from "@/lib/utils"
interface TextareaProps  extends React.TextareaHTMLAttributes<HTMLTextAreaElement> {  hasError?: boolean}
const Textarea = React.forwardRef<HTMLTextAreaElement, TextareaProps>(  ({ className, hasError, ...props }: TextareaProps, forwardedRef) => {    return (      <textarea        ref={forwardedRef}        className={cx(          // base          "flex min-h-[4rem] w-full rounded-md border px-3 py-1.5 shadow-xs outline-hidden transition-colors sm:text-sm",          // text color          "text-gray-900 dark:text-gray-50",          // border color          "border-gray-300 dark:border-gray-800",          // background color          "bg-white dark:bg-gray-950",          // placeholder color          "placeholder-gray-400 dark:placeholder-gray-500",          // disabled          "disabled:border-gray-300 disabled:bg-gray-100 disabled:text-gray-300",          "dark:disabled:border-gray-700 dark:disabled:bg-gray-800 dark:disabled:text-gray-500",          // focus          focusInput,          // error          hasError ? hasErrorInput : "",          // invalid (optional)          // "dark:aria-invalid:ring-red-400/20 aria-invalid:ring-2 aria-invalid:ring-red-200 aria-invalid:border-red-500 invalid:ring-2 invalid:ring-red-200 invalid:border-red-500"          className,        )}        tremor-id="tremor-raw"        {...props}      />    )  },)
Textarea.displayName = "Textarea"
export { Textarea, type TextareaProps }
```

## [](#example-disabled)Example: Disabled <a id="example-disabled"></a>
Preview
Code

```tsx
import { Textarea } from '@/components/Textarea';  export const TextareaDisabledExample = () => (  <div className="flex justify-center">    <Textarea placeholder="Disabled" disabled />  </div>)
```

## [](#example-textarea-with-error)Example: Textarea with error <a id="example-textarea-with-error"></a>

To style the Textarea for an error state, use the hasError prop.
Preview
Code
```tsx
import { Textarea } from '@/components/Textarea';  export const TextareaHasErrorExample = () => (  <div className="flex justify-center">    <Textarea hasError placeholder="Write something..." />  </div>);
```

## [](#api-reference-textarea)API Reference: Textarea <a id="api-reference-textarea"></a>

This component is based on the Textarea element and supports all of its props.
boolean
Default: false