---
title: Divider - Tremor
source_url: https://www.tremor.so/docs/ui/divider
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:26.537056Z'
content_hash: 1d9aa5124cce30e5fdb71bf3dcb2f074aeb606d69875cbb66fb83bff69fe1691
breadcrumbs: []
parent: null
order: 26
license: null
source_type: file
extracted_at: '2026-11-30T21:39:26.537056+00:00'
---

UI
# Divider

Separate content horizontally.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Divider)
Preview
Code
```tsx
import { Divider } from '@/components/Divider';
export const DividerHero = () => <Divider />;
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-component)Add component: <a id="add-component"></a>
1. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Divider [v1.0.0]
import React from "react"
import { cx } from "@/lib/utils"
type DividerProps = React.ComponentPropsWithoutRef<"div">
const Divider = React.forwardRef<HTMLDivElement, DividerProps>(  ({ className, children, ...props }, forwardedRef) => (    <div      ref={forwardedRef}      className={cx(        // base        "mx-auto my-6 flex w-full items-center justify-between gap-3 text-sm",        // text color        "text-gray-500 dark:text-gray-500",        className,      )}      tremor-id="tremor-raw"      {...props}    >      {children ? (        <>          <div            className={cx(              // base              "h-[1px] w-full",              // background color              "bg-gray-200 dark:bg-gray-800",            )}          />          <div className="whitespace-nowrap text-inherit">{children}</div>          <div            className={cx(              // base              "h-[1px] w-full",              // background color              "bg-gray-200 dark:bg-gray-800",            )}          />        </>      ) : (        <div          className={cx(            // base            "h-[1px] w-full",            // background color            "bg-gray-200 dark:bg-gray-800",          )}        />      )}    </div>  ),)
Divider.displayName = "Divider"
export { Divider }
```

## [](#example-divider-with-text-content)Example: Divider with text content <a id="example-divider-with-text-content"></a>

Place content inside a Divider to visually group it.
Preview
Code
Tickets Sold
1,587
Details
Ticket sales peaked in March, largely due to the "March Mountain Madness" event on March 12th, drawing significant tourist interest. Operational efficiencies and local hotel partnerships further boosted sales. Additionally, targeted social media promotions ahead of the event significantly increased online bookings.
```tsx
import { Divider } from "@/components/Divider"
export function DividerExample() {  return (    <>      <p className="text-sm text-gray-500 dark:text-gray-500">Tickets Sold</p>      <p className="text-3xl font-semibold text-gray-900 dark:text-gray-50">        1,587      </p>      <Divider>Details</Divider>      <p className="mt-2 text-sm leading-7 text-gray-500 dark:text-gray-500">        Ticket sales peaked in March, largely due to the "March Mountain        Madness" event on March 12th, drawing significant tourist interest.        Operational efficiencies and local hotel partnerships further boosted        sales. Additionally, targeted social media promotions ahead of the event        significantly increased online bookings.      </p>    </>  )}
```

## [](#example-divider-with-button-as-child)Example: Divider with button as child <a id="example-divider-with-button-as-child"></a>

A Button used as children inside a Divider.
Preview
Code
```tsx
import { Button } from "@/components/Button"import { Divider } from "@/components/Divider"
export const DividerButtonExample = () => (  <Divider>    <Button variant="secondary" className="rounded-full">      Show more    </Button>  </Divider>)
```

## [](#api-reference-divider)API Reference: Divider <a id="api-reference-divider"></a>

This component is based on the div element and supports all of its props.