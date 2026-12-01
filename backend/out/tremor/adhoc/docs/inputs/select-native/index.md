---
title: Select Native - Tremor
source_url: https://www.tremor.so/docs/inputs/select-native
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:24.494308Z'
content_hash: a07ba013c6f19cd97099255cbb1939f75f133449cadd3336b0cf5605c1e10af7
breadcrumbs: []
parent: null
order: 16
license: null
source_type: file
extracted_at: '2026-11-30T21:39:24.494308+00:00'
---

Inputs
# Select Native

A vanilla select component with custom styling.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/SelectNative)
Preview
Code
```tsx
import { SelectNative } from '@/components/SelectNative';
export const SelectNativeHero = () => (  <SelectNative>    <option value="0-18">18 and under</option>    <option value="19-39">19 to 39</option>    <option value="40-64">40 to 64</option>    <option value="65-infinity">65 and over</option>  </SelectNative>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install tailwind-variants
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor SelectNative [v1.0.0]
import React from "react"import { tv, type VariantProps } from "tailwind-variants"
import { cx, focusInput, hasErrorInput } from "@/lib/utils"
const selectNativeStyles = tv({  base: [    // base    "peer w-full cursor-pointer appearance-none truncate rounded-md border py-2 pl-3 pr-7 shadow-xs outline-hidden transition-all sm:text-sm",    // background color    "bg-white dark:bg-gray-950",    // border color    "border-gray-300 dark:border-gray-800",    // text color    "text-gray-900 dark:text-gray-50",    // placeholder color    "placeholder-gray-400 dark:placeholder-gray-500",    // hover    "hover:bg-gray-50 dark:hover:bg-gray-950/50",    // disabled    "disabled:pointer-events-none",    "disabled:bg-gray-100 disabled:text-gray-400",    "dark:disabled:border-gray-700 dark:disabled:bg-gray-800 dark:disabled:text-gray-500",    // focus    focusInput,    // invalid (optional)    // "dark:aria-invalid:ring-red-400/20 aria-invalid:ring-2 aria-invalid:ring-red-200 aria-invalid:border-red-500 invalid:ring-2 invalid:ring-red-200 invalid:border-red-500"  ],  variants: {    hasError: {      true: hasErrorInput,    },  },})
interface SelectNativeProps  extends React.InputHTMLAttributes<HTMLSelectElement>,    VariantProps<typeof selectNativeStyles> {}
const SelectNative = React.forwardRef<HTMLSelectElement, SelectNativeProps>(  ({ className, hasError, ...props }: SelectNativeProps, forwardedRef) => {    return (      <select        ref={forwardedRef}        className={cx(selectNativeStyles({ hasError }), className)}        tremor-id="tremor-raw"        {...props}      />    )  },)
SelectNative.displayName = "SelectNative"
export { SelectNative, selectNativeStyles, type SelectNativeProps }
```

## [](#example-selectnative-with-label)Example: SelectNative with label <a id="example-selectnative-with-label"></a>
Preview
Code

```tsx
import { Label } from "@/components/Label"import { SelectNative } from "@/components/SelectNative";
export const SelectNativeLabelExample = () => (  <>    <div className="mx-auto flex max-w-xs flex-col">      <Label htmlFor="age1">Select age</Label>      <SelectNative id="age1" className="mt-2">        <option value="0-18">18 and under</option>        <option value="19-39">19 to 39</option>        <option value="40-64">40 to 64</option>        <option value="65-infinity">65 and over</option>      </SelectNative>    </div>  </>);
```

## [](#example-selectnative-with-long-options)Example: SelectNative with long options <a id="example-selectnative-with-long-options"></a>
Preview
Code

```tsx
import { Label } from "@/components/Label"import { SelectNative } from '@/components/SelectNative';
export const SelectNativeLongOptionsExample = () => (  <>    <div className="mx-auto flex max-w-xs flex-col">      <Label htmlFor="model">Select model</Label>      <SelectNative id="model" className="mt-2">        <option value="gpt-3">          GPT-3 (Generative Pre-trained Transformer 3)        </option>        <option value="bert">          BERT (Bidirectional Encoder Representations from Transformers)        </option>        <option value="t5">T5 (Text-To-Text Transfer Transformer)</option>      </SelectNative>    </div>  </>);
```

## [](#example-selectnative-with-error)Example: SelectNative with error <a id="example-selectnative-with-error"></a>

To style the SelectNative for an error state, use the hasError prop.
Preview
Code
```tsx
import { Label } from "@/components/Label"import { SelectNative } from '@/components/SelectNative';
export const SelectNativeHasErrorExample = () => (  <>    <div className="mx-auto flex max-w-xs flex-col">      <Label htmlFor="age-error">Select age</Label>      <SelectNative id="age-error" hasError className="mt-2">        <option value="0-18">18 and under</option>        <option value="19-39">19 to 39</option>        <option value="40-64">40 to 64</option>        <option value="65-infinity">65 and over</option>      </SelectNative>    </div>  </>);
```

## [](#api-reference-selectnative)API Reference: SelectNative <a id="api-reference-selectnative"></a>

This component is based on the select element and supports all of its props.
boolean
Default: false