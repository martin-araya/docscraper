---
title: Slider - Tremor
source_url: https://www.tremor.so/docs/inputs/slider
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:22.796971Z'
content_hash: 29f808ea2be9fbf30f2e71ffbf308c89dd1112781a21106fe1549ba0e21e91b0
breadcrumbs: []
parent: null
order: 17
license: null
source_type: file
extracted_at: '2026-11-30T21:39:22.796971+00:00'
---

Inputs
# Slider

Choose one or multiple values from a specified range.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/slider)
[API Reference](https://www.radix-ui.com/primitives/docs/components/slider#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Slider)
Preview
Code
```tsx
"use client"
import { Slider } from "@/components/Slider"
export const SliderHero = () => (  <Slider    defaultValue={[55]}    className="mx-auto my-8 data-[orientation='horizontal']:w-[65%]"  />)
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-slider
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Slider [v1.0.0]
"use client"
import * as React from "react"import * as SliderPrimitive from "@radix-ui/react-slider"
import { cx, focusRing } from "@/lib/utils"
interface SliderProps  extends React.ComponentPropsWithoutRef<typeof SliderPrimitive.Root> {  ariaLabelThumb?: string}
const Slider = React.forwardRef<  React.ElementRef<typeof SliderPrimitive.Root>,  SliderProps>(({ className, ariaLabelThumb, ...props }, forwardedRef) => {  const value = props.value || props.defaultValue  return (    <SliderPrimitive.Root      ref={forwardedRef}      className={cx(        // base        "relative flex cursor-pointer touch-none select-none",        // orientation        "data-[orientation='horizontal']:w-full data-[orientation='horizontal']:items-center",        "data-[orientation='vertical']:h-full data-[orientation='vertical']:w-fit data-[orientation='vertical']:justify-center",        // disabled        "data-disabled:pointer-events-none",        className,      )}      tremor-id="tremor-raw"      {...props}    >      <SliderPrimitive.Track        className={cx(          // base          "relative grow overflow-hidden rounded-full bg-gray-200 dark:bg-gray-800",          // orientation          "data-[orientation='horizontal']:h-1.5 data-[orientation='horizontal']:w-full",          "data-[orientation='vertical']:h-full data-[orientation='vertical']:w-1.5",        )}      >        <SliderPrimitive.Range          className={cx(            // base            "absolute rounded-full bg-blue-500 dark:bg-blue-500",            // orientation            "data-[orientation='horizontal']:h-full",            "data-[orientation='vertical']:w-full",            // disabled            "data-disabled:bg-gray-300 dark:data-disabled:bg-gray-700",          )}        />      </SliderPrimitive.Track>      {value?.map((_, index) => (        <SliderPrimitive.Thumb          key={index}          className={cx(            // base            "block size-[17px] shrink-0 rounded-full border shadow-sm transition-all",            // boder color            "border-gray-400 dark:border-gray-500",            // background color            "bg-white",            // disabled            "data-disabled:pointer-events-none data-disabled:bg-gray-200 dark:data-disabled:border-gray-800 dark:data-disabled:bg-gray-600",            focusRing,            "outline-offset-0",          )}          aria-label={ariaLabelThumb}        />      ))}    </SliderPrimitive.Root>  )})
Slider.displayName = SliderPrimitive.Root.displayName
export { Slider }
```

## [](#example-with-range)Example: With Range <a id="example-with-range"></a>
Preview
Code

```tsx
"use client"
import { Slider } from "@/components/Slider"
export const SliderRangeExample = () => (  <Slider    defaultValue={[55, 75]}    className="mx-auto my-8 data-[orientation='horizontal']:w-[65%]"  />)
```

## [](#example-step-size-10-and-max-value-50)Example: Step size 10 and max value 50 <a id="example-step-size-10-and-max-value-50"></a>
Preview
Code

```tsx
"use client"
import { Slider } from "@/components/Slider"
export const SliderStepMaxExample = () => (  <Slider    defaultValue={[20]}    step={10}    max={50}    className="mx-auto my-8 data-[orientation='horizontal']:w-[65%]"  />)
```

## [](#example-vertical-orientation)Example: Vertical orientation <a id="example-vertical-orientation"></a>
Preview
Code

```tsx
"use client"
import { Slider } from "@/components/Slider"
export const SliderVerticalExample = () => (  <div className="h-48">    <Slider defaultValue={[55]} orientation="vertical" className="mx-auto" />  </div>)
```

## [](#example-controlled)Example: Controlled <a id="example-controlled"></a>
Preview
Code

Slider value:55, 75
```tsx
"use client"
import React from "react"
import { Button } from "@/components/Button"import { Card } from "@/components/Card"import { Divider } from "@/components/Divider"import { Slider } from "@/components/Slider"
export const SliderControlledExample = () => {  const [value, setValue] = React.useState([55, 75])
  return (    <Card className="mx-auto w-96">      <form        onSubmit={(event) => {          // eslint-disable-next-line @typescript-eslint/no-unused-expressions          event.preventDefault(),            alert("Submitted: " + `${value[0]}, ${value[1]}`)        }}        onReset={() => setValue([55, 75])}      >        <Slider id="a" value={value} onValueChange={setValue} />        <Divider />        <div className="flex gap-4">          <Button type="submit" className="mt-2 w-fit">            Submit          </Button>
          <Button type="reset" variant="secondary" className="mt-2 w-fit">            Reset Input          </Button>        </div>      </form>      <Divider />      <p className="mt-2 text-sm text-gray-500">        Slider value:        <span className="ml-1 font-semibold text-gray-900 dark:text-gray-50">          {value[0]}, {value[1]}        </span>      </p>    </Card>  )}
```

## [](#api-reference-slider)API Reference: Slider <a id="api-reference-slider"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/slider#api-reference).
string