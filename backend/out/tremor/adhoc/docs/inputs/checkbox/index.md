---
title: Checkbox - Tremor
source_url: https://www.tremor.so/docs/inputs/checkbox
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:27.066831Z'
content_hash: 116bb30e7286411c539a025c2684c3ae8ef576b819ffa8874bb8f0a6b06ca83b
breadcrumbs: []
parent: null
order: 7
license: null
source_type: file
extracted_at: '2026-11-30T21:39:27.066831+00:00'
---

Inputs
# Checkbox

Well, a checkbox. Switch between a checked, unchecked and indeterminate state.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/checkbox)
[API Reference](https://www.radix-ui.com/primitives/docs/components/checkbox#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Checkbox)
Preview
Code
```tsx
import { Checkbox } from '@/components/Checkbox';
export const CheckboxHero = () => (  <div className="flex justify-center">    <Checkbox />  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-checkbox
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Checkbox [v1.0.0]
import React from "react"import * as CheckboxPrimitives from "@radix-ui/react-checkbox"
import { cx, focusRing } from "@/lib/utils"
const Checkbox = React.forwardRef<  React.ElementRef<typeof CheckboxPrimitives.Root>,  React.ComponentPropsWithoutRef<typeof CheckboxPrimitives.Root>>(({ className, checked, ...props }, forwardedRef) => {  return (    <CheckboxPrimitives.Root      ref={forwardedRef}      {...props}      checked={checked}      className={cx(        // base        "relative inline-flex size-4 shrink-0 appearance-none items-center justify-center rounded-sm shadow-xs outline-hidden ring-1 ring-inset transition duration-100 enabled:cursor-pointer",        // text color        "text-white dark:text-gray-50",        // background color        "bg-white dark:bg-gray-950",        // ring color        "ring-gray-300 dark:ring-gray-800",        // disabled        "data-disabled:bg-gray-100 data-disabled:text-gray-400 data-disabled:ring-gray-300",        "dark:data-disabled:bg-gray-800 dark:data-disabled:text-gray-500 dark:data-disabled:ring-gray-700",        // checked and enabled        "enabled:data-[state=checked]:bg-blue-500 enabled:data-[state=checked]:ring-0 enabled:data-[state=checked]:ring-transparent",        // indeterminate        "enabled:data-[state=indeterminate]:bg-blue-500 enabled:data-[state=indeterminate]:ring-0 enabled:data-[state=indeterminate]:ring-transparent",        // focus        focusRing,        className,      )}      tremor-id="tremor-raw"    >      <CheckboxPrimitives.Indicator        asChild        className="flex size-full items-center justify-center"      >        {checked === "indeterminate" ? (          <svg            aria-hidden="true"            width="16"            height="16"            viewBox="0 0 16 16"            fill="none"            xmlns="http://www.w3.org/2000/svg"          >            <line              stroke="currentColor"              strokeLinecap="round"              strokeWidth="2"              x1="4"              x2="12"              y1="8"              y2="8"            ></line>          </svg>        ) : (          <svg            aria-hidden="true"            width="16"            height="16"            viewBox="0 0 16 16"            fill="none"            xmlns="http://www.w3.org/2000/svg"          >            <path              d="M11.2 5.59998L6.79999 9.99998L4.79999 7.99998"              stroke="currentColor"              strokeLinecap="round"              strokeLinejoin="round"              strokeWidth="2"            ></path>          </svg>        )}      </CheckboxPrimitives.Indicator>    </CheckboxPrimitives.Root>  )})
Checkbox.displayName = "Checkbox"
export { Checkbox }
```

## [](#example)Example <a id="example"></a>
Preview
Code

```tsx
import { Checkbox } from '@/components/Checkbox';import { Label } from '@/components/Label';
export const CheckboxDefaultExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox id="r1" />    <Label htmlFor="r1">I'd like to be notified by SMS.</Label>  </div>);
```

## [](#example-defaultchecked)Example: DefaultChecked <a id="example-defaultchecked"></a>
Preview
Code

```tsx
import { Checkbox } from '@/components/Checkbox';import { Label } from '@/components/Label';
export const CheckboxDefaultCheckedExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox defaultChecked id="r2" />    <Label htmlFor="r2">    I'd like to be notified by SMS.    </Label>  </div>);
```

## [](#example-disabled-checkbox)Example: Disabled checkbox <a id="example-disabled-checkbox"></a>
Preview
Code

```tsx
import { Checkbox } from '@/components/Checkbox';import { Label } from '@/components/Label';
export const CheckboxDisabledExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox disabled id="r1" />    <Label disabled htmlFor="r1">    I'd like to be notified by SMS.    </Label>  </div>);
```

## [](#example-indeterminate)Example: Indeterminate <a id="example-indeterminate"></a>

State indeterminate is used to represent a mixed or partially selected state, typically used when dealing with hierarchical selections, such as selecting subcategories within a category (e.g., selecting some but not all files within a folder).
Also check out this [Tremor Block](https://blocks.tremor.so/blocks/table-actions#table-action-4) example to see a demo in real life.
Preview
Code
```tsx
import { Checkbox } from '@/components/Checkbox';import { Label } from '@/components/Label';
export const CheckboxIndeterminateExample = () => (  <div className="flex items-center justify-center gap-2">    <Checkbox id="r3" checked="indeterminate" />    <Label htmlFor="r3">Select all rows</Label>  </div>);
```

## [](#example-controlled-checkbox)Example: Controlled checkbox <a id="example-controlled-checkbox"></a>
Preview
Code

```tsx
import React from "react"import { Button } from "@/components/Button"import { Checkbox } from "@/components/Checkbox"
export const CheckboxControlledExample = () => {  const [checked, setChecked] = React.useState(true)
  return (    <div className="flex flex-col items-center gap-4">      <Checkbox        checked={checked}        onCheckedChange={() => setChecked(!checked)}      />      <Button variant="secondary" onClick={() => setChecked(!checked)}>        Set {checked ? "Unchecked" : "Checked"}      </Button>    </div>  )}
```

## [](#api-reference-checkbox)API Reference: Checkbox <a id="api-reference-checkbox"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/checkbox#api-reference).