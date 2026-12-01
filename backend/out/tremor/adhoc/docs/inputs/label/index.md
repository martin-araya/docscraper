---
title: Label - Tremor
source_url: https://www.tremor.so/docs/inputs/label
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:25.566110Z'
content_hash: 73b3ef8a5b74240bd5666f82274a1d2aa4ed63a7aa9ee4aa41ab2f2f09fb2f05
breadcrumbs: []
parent: null
order: 12
license: null
source_type: file
extracted_at: '2026-11-30T21:39:25.566110+00:00'
---

Inputs
# Label

Renders an accessible label.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/label)
[API Reference](https://www.radix-ui.com/primitives/docs/components/label#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Label)
Preview
Code
```tsx
import { Label } from '@/components/Label';
export const LabelHero = () => (  <div className="flex justify-center">    <Label>Accept terms and conditions</Label>  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-label
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Label [v0.0.2]
import React from "react"import * as LabelPrimitives from "@radix-ui/react-label"
import { cx } from "@/lib/utils"
interface LabelProps  extends React.ComponentPropsWithoutRef<typeof LabelPrimitives.Root> {  disabled?: boolean}
const Label = React.forwardRef<  React.ElementRef<typeof LabelPrimitives.Root>,  LabelProps>(({ className, disabled, ...props }, forwardedRef) => (  <LabelPrimitives.Root    ref={forwardedRef}    className={cx(      // base      "text-sm leading-none",      // text color      "text-gray-900 dark:text-gray-50",      // disabled      {        "text-gray-400 dark:text-gray-600": disabled,      },      className,    )}    aria-disabled={disabled}    tremor-id="tremor-raw"    {...props}  />))
Label.displayName = "Label"
export { Label }
```

## [](#example-label-with-checkbox)Example: Label with Checkbox <a id="example-label-with-checkbox"></a>

You can combine the Label with any input element.
Preview
Code
```tsx
import { Checkbox } from "@/components/Checkbox"import { Label } from "@/components/Label"
export const LabelExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox id="r1" />    <Label htmlFor="r1">Accept terms and conditions</Label>  </div>);
```

## [](#example-label-with-disabled-state-and-checkbox)Example: Label with disabled state and Checkbox <a id="example-label-with-disabled-state-and-checkbox"></a>
Preview
Code

```tsx
import { Checkbox } from "@/components/Checkbox"import { Label } from "@/components/Label"
export const LabelDisabledExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox disabled id="r2" />    <Label disabled htmlFor="r2">      Accept terms and conditions    </Label>  </div>);
```

## [](#api-reference-label)API Reference: Label <a id="api-reference-label"></a>

This component is based on the Label component and supports all of its props.
boolean
Default: false
This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/label).